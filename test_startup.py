"""Exercise desktop startup and file monitoring without real printing."""

import os
import runpy
import stat
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication


class StartupTest(unittest.TestCase):
    def test_direct_launch_opens_idle_window(self):
        test = self
        observations = []
        callback_errors = []

        class InstrumentedApplication(QApplication):
            def exec_(self):
                def check_window():
                    try:
                        windows = [
                            w for w in self.topLevelWidgets()
                            if w.windowTitle() == "Hot Folder by binesheb"
                        ]
                        test.assertEqual(len(windows), 1)
                        window = windows[0]
                        test.assertTrue(window.isVisible())
                        test.assertFalse(window.start_button.isEnabled())
                        test.assertTrue(window.select_folder_button.isEnabled())
                        test.assertFalse(window.monitor_timer.isActive())
                        test.assertIsNone(window.folder_path)
                        observations.append("idle")
                    except Exception as exc:
                        # Do not let Python exceptions escape through a Qt callback.
                        callback_errors.append(exc)
                    finally:
                        self.quit()

                QTimer.singleShot(0, check_window)
                QTimer.singleShot(5000, self.quit)
                return super().exec_()

        # Substitute only an instrumented application subclass, not Qt's SIP
        # exec_ method. The actual window and event loop still run on Windows.
        with patch("PyQt5.QtWidgets.QApplication", InstrumentedApplication):
            with patch("win32api.ShellExecute") as print_file:
                with self.assertRaises(SystemExit) as exited:
                    runpy.run_path("source_code", run_name="__main__")
                self.assertEqual(exited.exception.code, 0)
                print_file.assert_not_called()
        if callback_errors:
            raise callback_errors[0]
        self.assertEqual(observations, ["idle"])


class FileStabilityTest(unittest.TestCase):
    def setUp(self):
        self.poll = runpy.run_path("source_code")["PrintFolderApp"].check_for_new_files
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.folder = Path(scratch.name) / "watch"
        self.folder.mkdir()
        self.file = self.folder / "synthetic.txt"
        self.file.write_text("test", encoding="utf-8")
        self.app = SimpleNamespace(
            folder_path=str(self.folder),
            file_list=[],
            pending_files={},
            print_option="/P /DDUPLEX=1",
            status_label=Mock(),
        )

    def test_folder_read_failure_breaks_stability(self):
        with patch("win32api.ShellExecute", return_value=33) as print_file:
            self.poll(self.app)
            with patch("os.listdir", side_effect=PermissionError("synthetic scan error")):
                self.poll(self.app)
            self.poll(self.app)
            print_file.assert_not_called()
            self.poll(self.app)
            self.poll(self.app)
            print_file.assert_called_once()

    def test_file_stat_failure_breaks_stability(self):
        actual_stat = os.stat

        def intermittent_stat(path, *args, **kwargs):
            if os.fspath(path) == str(self.file):
                raise PermissionError("synthetic file error")
            return actual_stat(path, *args, **kwargs)

        with patch("win32api.ShellExecute", return_value=33) as print_file:
            self.poll(self.app)
            with patch("os.stat", side_effect=intermittent_stat):
                self.poll(self.app)
            self.poll(self.app)
            print_file.assert_not_called()
            self.poll(self.app)
            print_file.assert_called_once()

    def test_changed_file_identity_requires_another_poll(self):
        actual_stat = os.stat

        def replacement_stat(path, *args, **kwargs):
            observed = actual_stat(path, *args, **kwargs)
            if os.fspath(path) == str(self.file):
                # Same size and timestamp, but a different filesystem identity.
                return SimpleNamespace(
                    st_mode=observed.st_mode,
                    st_size=observed.st_size,
                    st_mtime_ns=observed.st_mtime_ns,
                    st_dev=observed.st_dev,
                    st_ino=observed.st_ino + 1,
                )
            return observed

        with patch("win32api.ShellExecute", return_value=33) as print_file:
            self.poll(self.app)
            with patch("os.stat", side_effect=replacement_stat):
                self.poll(self.app)
                print_file.assert_not_called()
                self.poll(self.app)
            print_file.assert_called_once()

    def test_link_and_reparse_point_never_submit(self):
        actual_stat = os.stat

        for mode, attributes in (
            (stat.S_IFLNK, 0),
            (stat.S_IFREG, stat.FILE_ATTRIBUTE_REPARSE_POINT),
        ):
            with self.subTest(mode=mode, attributes=attributes):
                self.app.file_list = []
                self.app.pending_files = {}
                calls = []

                def linked_stat(path, *args, **kwargs):
                    if os.fspath(path) == str(self.file):
                        calls.append(kwargs.get("follow_symlinks"))
                        return SimpleNamespace(st_mode=mode, st_file_attributes=attributes)
                    return actual_stat(path, *args, **kwargs)

                with patch("os.stat", side_effect=linked_stat):
                    with patch("win32api.ShellExecute") as print_file:
                        self.poll(self.app)
                        self.poll(self.app)
                        print_file.assert_not_called()
                self.assertEqual(calls, [False])
                self.assertEqual(self.app.pending_files, {})

    def test_pending_file_replaced_by_link_never_submits(self):
        actual_stat = os.stat

        def replaced_stat(path, *args, **kwargs):
            if os.fspath(path) == str(self.file):
                self.assertIs(kwargs.get("follow_symlinks"), False)
                return SimpleNamespace(st_mode=stat.S_IFLNK, st_file_attributes=0)
            return actual_stat(path, *args, **kwargs)

        with patch("win32api.ShellExecute") as print_file:
            self.poll(self.app)
            with patch("os.stat", side_effect=replaced_stat):
                self.poll(self.app)
            self.poll(self.app)
            print_file.assert_not_called()
        self.assertEqual(self.app.pending_files, {})

    def test_directories_never_print_and_failed_request_not_retried(self):
        (self.folder / "directory").mkdir()
        with patch("win32api.ShellExecute", return_value=31) as print_file:
            self.poll(self.app)
            self.poll(self.app)
            self.poll(self.app)
            self.assertEqual(self.app.pending_files, {})
            print_file.assert_called_once_with(
                0, "print", str(self.file), self.app.print_option, ".", 0
            )


if __name__ == "__main__":
    unittest.main()
