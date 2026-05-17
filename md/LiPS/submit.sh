#!/bin/bash -l

#SBATCH --job-name=lips_520
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --qos=high
#SBATCH --time=10-00:00:00
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=2
#SBATCH --gpus=1

module purge

conda activate carnet

python run_md.py 1 20 35 520 300000

scontrol show job $SLURM_JOBID
