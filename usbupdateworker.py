import sys
import getpass
from global_def import *
import os
import platform
import usbfilewatcher


class UsbUpdateWorker:

    def __init__(self, **kwargs):
        user_name = getpass.getuser()
        log.debug("user_name : %s", user_name)
        path = "/media/" + user_name
        self.watch_paths = [path]  # ["/media/venom"]
        self.updatefilewatcher = None

        try:
            self.updatefilewatcher = usbfilewatcher.UpdateFileWatcher(self.watch_paths, self.show_notification_path)
        except Exception as e:
            log.fatal(e)

    def show_notification_path(self, path : str):
        log.debug("got notification from %s", path)
        log.debug("platform : %s", platform.machine())
        if platform.machine() not in ("i386", "AMD64", "x86_64") :
            try:
                log.debug("start sw update")
                system_cmd = "sudo swupdate -i " + path + " -k /usr/lib/swupdate/mycert.cert.pem"
                os.system(system_cmd)
            except Exception as e:
                log.debug(e)
            # self.swu_file_list.clear()
            # self.get_swu_file_list(path)

