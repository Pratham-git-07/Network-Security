import sys

def handle_exception(error):
    _,_,exc_tb = sys.exc_info()

    filename = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    return (
        f'Error in : {filename}',
        f'Line number {line_number} : {error}'
    )

class NetworkSecurityException(Exception):
    def __init__(self, error):
        self.error_message = handle_exception(error)
        super().__init__(self.error_message)
