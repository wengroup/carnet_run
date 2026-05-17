import sys
import numpy as np

from carnet.ase.calculator import CarnetCalculator
from ase.io import read, Trajectory
from ase import units
from ase.constraints import FixCom
from ase.md.nose_hoover_chain import NoseHooverChainNVT
from ase.md import MDLogger

from ase.md.velocitydistribution import (
    MaxwellBoltzmannDistribution,
    Stationary,
    ZeroRotation,
)


def run_dynamics(
    atoms,
    model_path,
    T: float = 300,
    timestep: float = 1.0,
    ttime: float = 20,
    steps: int = 1000,
    device: str = "cpu",
    seed: int = 35,
):

    # Init velocity
    MaxwellBoltzmannDistribution(
        atoms,
        temperature_K=T,
        rng=np.random.RandomState(seed),  # set random seed for reproducibility
    )

    # remove center of mass momentum
    Stationary(atoms)

    # remove rotational momentum
    ZeroRotation(atoms)

    # add constrains to fix center of mass
    # c = FixCom()
    # atoms.set_constraint(c)

    atoms.calc = CarnetCalculator(model_path, device=device, need_stress=False)

    dyn = NoseHooverChainNVT(
        atoms,
        temperature_K=T,
        timestep=timestep * units.fs,
        tdamp=ttime * units.fs,
        tchain=1,  # tchain=1 gives the standard Nose-Hoover thermostat
    )

    logger = MDLogger(dyn, atoms, f"md-T{T}.log", mode="w")
    dyn.attach(logger, interval=10)

    traj = Trajectory(f"md-T{T}.traj", mode="w", atoms=atoms)
    dyn.attach(traj.write, interval=100)

    dyn.run(steps)


if __name__ == "__main__":

    timestep = float(sys.argv[1])  # e.g. 1
    ttime = timestep * float(sys.argv[2])  # e.g. 100
    seed = int(sys.argv[3])  # e.g. 1
    T = float(sys.argv[4])  # e.g. 300
    steps = int(sys.argv[5])  # e.g. 50000

    filename = "lips_config.xyz"
    atoms = read(filename)
    atoms = atoms.repeat((2, 2, 2))

    # NOTE, change this
    model_path =

    run_dynamics(
        atoms,
        model_path,
        T=T,
        timestep=timestep,
        ttime=ttime,
        steps=steps,
        device="cuda",
        seed=seed,
    )
