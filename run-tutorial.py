import multiprocessing
import os, glob, sys, time
from functools import partial
import subprocess

# Creating the tuple of all the tests
all_test = glob.glob("*.py")

tests = {
    "coreA":[
      "boundary.py",
      "cppfunctions.py",
      "concepts.py",
      "discontinuousgalerkin.py",
      "geoview.py",
      "dune-corepy.py",
      "filteredgridview.py",
      "lineplot.py",
      "othergrids.py",
      "levelgridview.py",
      "elasticity.py",
      "biharmonic_IPC0.py",
      "cylinder.py",
      "parallelization.py",
    ],
    "coreB":[
      "solversInternal.py",
      "dune-fempy.py",
      "laplace-adaptive.py",
      "laplace-dwr.py",
      "laplace-dwr-algorithm.py",
      "mcf.py",
      "mcf-algorithm.py",
      "spiral.py",
      "backuprestore.py",
      "uzawa-scipy.py",
      "evalues_laplace.py",
      "crystal.py",
      "wave.py",
      "parallelrun.py",
    ],
    "extensions":[
      "solversExternal.py",
      "chemical.py",
      "chimpl.py",
      "euler.py", 
      "twophaseflow.py",      # does not terminate on MACOs
      "vemdemo.py",
      "monolithicStokes.py",
      "fieldsplitStokes.py",
      "overview_of_advection_solver.py",
    ]}

if False: # just for quick testing - change to False for full tutorial build
    tests = {
        "coreA":[
          "crystal.py",
          "wave.py",
          "parallelrun.py",
        ],
        "coreB":[
          "crystal.py",
        ],
        "extensions":[
          "cylinder.py"
        ]}

disabled = ["3dexample.py","parallelrun.py",
            "mixed_poisson.py",                    # malloc(): unsorted double linked list corrupted
]

def makeNotebook(base,script,notebook):
    # simply running make fails with 'parallelrun' for some reason
    # possibly jupytext --execute is a problem
    # use papermil or try to run jupytext and the jupyter execute call by
    # hand - needs investigating
    cmd = ['cmake','--build','build-cmake','--target',f'{base}_nb']
    print("...",cmd,flush=True)
    result = subprocess.run(cmd)
    ret = result.returncode
    return ret

# This block of code enables us to call the script from command line.
def execute(process, make_notebook):

    if sys.version_info.minor < 10 and "overview_of_advection_solver" in process:
        # Leads to ValueError: numpy.dtype size changed, may indicate binary incompatibility. Expected 96 from C header, got 88 from PyObject
        print("Skipping landlab example due to issue with Python 3.9")
        return [process,'skipped']
    if process in disabled:
        return [process,'disabled']

    print("START:",process,"...",flush=True)
    script = process
    base = process[:-3] # remove .py
    codeOnly = f"{base}_script.py"
    notebook = f"{base}_nb.ipynb"

    # first generate and run code only script
    cmd = ['cmake','--build', 'build-cmake', '--target',f"{base}_script"]
    print("...",cmd,flush=True)
    result = subprocess.run(cmd)
    ret = result.returncode
    if not ret == 0:
        return [process,'failed [build script]']

    cmd = ['env','PYTHONUNBUFFERED=1','DUNEPY_DISABLE_PLOTTING=1','python',codeOnly]
    print("...",cmd,flush=True)
    start = time.time()
    result = subprocess.run(cmd, cwd="build-cmake/demos")
    ret = result.returncode
    used = time.time() - start
    print("...",codeOnly,f"completed ({ret}) in {used}sec",flush=True)
    if not ret == 0:
        return [process,'failed [run script]']
    
    # on success also build notebook
    if make_notebook == 1 and ret == 0:
        start = time.time()
        ret = makeNotebook(base,script,notebook)
        used2 = time.time() - start
        print("...",notebook,f"completed ({ret}) in {used2}sec",flush=True)
        used += used2
        if not ret == 0:
            return [process,'failed [notebook]']

    return [script,ret,used]

if __name__ == "__main__":
    examples = sys.argv[1]   # which subset of tests to execute
                             # i.e. coreA, coreB, extensions
    cores = sys.argv[2]      # how many cores are available to run scripts in parallel
                             # not used at the moment actual scripts are
                             # run in serial (see Pool below)
    make_notebook = int(sys.argv[3])
    print("Make notebook?", make_notebook)

    print(f"Have {cores} cores available",flush=True)

    # now run the actual script subset could be in parallel but currently isn't
    process_pool = multiprocessing.Pool(processes = 1)
    ret = process_pool.map(partial(execute,make_notebook=make_notebook), tests[examples])

    # print which script succeeded and which failed
    ret.sort()
    for r in ret:
        print(r)

    # exit with error if one or more scripts failed
    success = all([r[1]==0 or r[1]=="disabled" or r[1]=="skipped"
                   for r in ret])
    print("RETURN",success)
    sys.exit(0 if success else 1)
