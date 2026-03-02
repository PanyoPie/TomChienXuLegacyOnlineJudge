result = [[{"accepted_or_not": False, "return_result": "5", "status_code": "WA", "standard_error_result": "", "point": 0, "feedback": "(\u2267\ufe4f\u2266) Life doesn't always operate like the way we want! Be strong!", "time": 0.20258469999953377, "memory": 1.6640625}, {"accepted_or_not": False, "return_result": "1", "status_code": "WA", "standard_error_result": "", "point": 0, "feedback": "(\u2267\ufe4f\u2266) Life doesn't always operate like the way we want! Be strong!", "time": 0.1069696999993539, "memory": 1.6640625}, {"accepted_or_not": False, "return_result": "2", "status_code": "WA", "standard_error_result": "", "point": 0, "feedback": "(\u2267\ufe4f\u2266) Life doesn't always operate like the way we want! Be strong!", "time": 0.17013300000053277, "memory": 1.6640625}, {"accepted_or_not": False, "return_result": "1", "status_code": "WA", "standard_error_result": "", "point": 0, "feedback": "(\u2267\ufe4f\u2266) Life doesn't always operate like the way we want! Be strong!", "time": 0.17825230000016745, "memory": 1.671875}, {"accepted_or_not": False, "return_result": "10", "status_code": "WA", "standard_error_result": "", "point": 0, "feedback": "(\u2267\ufe4f\u2266) Life doesn't always operate like the way we want! Be strong!", "time": 0.13770730000032927, "memory": 1.671875}]]

import socketio

io = socketio.Client()

io.connect("http://127.0.0.1:80", wait_timeout=10)

# print(io.emit("render_markdown", ("75904a93-d729-456b-b3ac-cb190720486c")))