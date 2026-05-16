#!/usr/bin/env python
import os
class Trainr:
  def __init__(self):
    pth, fs, chunk = 'data/', '', int(31337313373133731337).to_bytes(16, 'big') * 700000
    for i in range(1000):
      pth = f'data/folder{i}/'
      fs = f'{pth}file{i}.py'
      os.makedirs(pth)
      with open(fs, 'w') as f:
        data = f'#!/usr/bin/env python\nif __name__ == "__main__":\n  dat = {chunk}\n'
        f.write(data)

if __name__ == '__main__':
  t = Trainr()
