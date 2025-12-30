
import time
import usbupdateworker

if __name__ == '__main__':
    usbupdateworker = usbupdateworker.UsbUpdateWorker()
    while True:
        time.sleep(1)
