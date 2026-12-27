import sys;A='/tmp/claude-0/s/864549638012/scratchpad/ad/AnimatedDrawings';sys.path[:0]=[A,A+'/examples']
import annotations_to_animation as X
o,m,r=sys.argv[1:];X.annotations_to_animation(o,f'{A}/examples/config/motion/{m}.yaml',f'{A}/examples/config/retarget/{r}.yaml')
