raw_input = input()
clean_input = raw_input.replace(' ','')
print(clean_input)
sample_package = int(clean_input, 16)

def dales_algorithm(raw):
  x_ot = raw[2:4] + raw[0:2]
  y_ot = raw[6:8] + raw[4:6]
  
  if f"{int(x_ot, 16):016b}"[0] == '0':
    x_pndig = -1
    x_pnbn = 0
  else:
    x_pndig = 1
    x_pnbn = 2**15
  
  if f"{int(y_ot, 16):016b}"[0] == '0':
    y_pndig = -1
    y_pnbn = 0
  else:
    y_pndig = 1
    y_pnbn = 2**15
  
  x = (int(((((int(raw[0:2], 16) + (int(raw[2:4], 16) * 256)) - x_pnbn) * x_pndig) + 5196) / 81.187)) - 1
  y = (int(((((int(raw[4:6], 16) + (int(raw[6:8], 16) * 256)) - y_pnbn) * y_pndig)) / 92.5)) - 1
  
  return (x, y)

def parse_package(hex_num):
  # hex to string for slicing
  hex_str = f"{hex_num:030X}"

  # validate package
  package_len = len(hex_str)
  expected_len = 60

  if package_len != expected_len:
    return False

  header = hex_str[0:8]
  footer = hex_str[56:61]
  expected_header = 'AAFF0300'
  expected_footer = '55CC'

  if header != expected_header or footer != expected_footer:
    return False

  # slice package into target sections
  target_a = hex_str[8:16]
  target_b = hex_str[24:32]
  target_c = hex_str[40:48]
  targets = [target_a, target_b, target_c]

  coords = []
  for t in targets:
    if int(t, 16) != 0:
      # insert dale's code here:
      coords.append(dales_algorithm(t))
      pass
  
  return coords

print(parse_package(sample_package))
 




