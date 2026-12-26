# Home lab

A two-node Kubernetes cluster on one Windows PC, built from code.

| VM | Role | Address | Memory | CPUs |
| --- | --- | --- | --- | --- |
| lab-1 | k3s server, runs Ansible | 192.168.56.11 | 4 GB | 2 |
| lab-2 | k3s agent | 192.168.56.12 | 3 GB | 2 |

## Requirements

- VirtualBox and Vagrant
- 7 GB of free memory, and 35 GB free on the drive that holds the VMs (an SSD if possible)

## Build it

```
vagrant up
vagrant ssh lab-1 -c "kubectl get nodes -o wide"
```

## Remove it

```
vagrant destroy -f
```

## How it works

1. Vagrant creates lab-2, then lab-1.
2. Vagrant installs Ansible on lab-1, so Windows does not need it.
3. Ansible turns off SSH password logins and limits log size on both VMs.
4. Ansible installs the k3s server on lab-1 and joins lab-2 to it.
5. The run ends only when both nodes report Ready.
