"""Exercise the desktop entry point without running an event loop or printing."""

import runpy
import unittest
from unittest.mock import patch

from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication


class StartupTest(unittest.TestCase):
    def test_direct_launch_opens_idle_window(self):
        def check_window():
            windows = [
                w for w in QApplication.topLevelWidgets()
                if w.windowTitle() == "Hot Folder by binesheb"
            ]
            self.assertEqual(len(windows), 1)
            self.assertTrue(windows[0].isVisible())
            self.assertFalse(windows[0].start_button.isEnabled())
            self.assertTrue(windows[0].select_folder_button.isEnabled())
            self.assertFalse(windows[0].monitor_timer.isActive())
            self.assertIsNone(windows[0].folder_path)
            self.assertFalse(any(timer.isActive() for timer in windows[0].findChildren(QTimer)))
            return 0

        with patch.object(QApplication, "exec_", side_effect=check_window) as event_loop:
            with patch("win32api.ShellExecute") as print_file:
                with self.assertRaises(SystemExit) as exited:
                    runpy.run_path("source_code", run_name="__main__")
                self.assertEqual(exited.exception.code, 0)
                event_loop.assert_called_once()
                print_file.assert_not_called()


if __name__ == "__main__":
    unittest.main()
