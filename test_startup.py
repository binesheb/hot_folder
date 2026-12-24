"""Exercise the desktop entry point and real Qt event loop without printing."""

import runpy
import unittest
from unittest.mock import patch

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


if __name__ == "__main__":
    unittest.main()
