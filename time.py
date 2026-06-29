secondinput = int(input())
mininput = secondinput//60
secondinput = secondinput%60
hourinput = mininput//60
mininput = mininput%60
print(f'{hourinput}:{mininput}:{secondinput}')
