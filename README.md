# Job tracker home lab

A Python web app that tracks job applications, running on two Linux servers that are built entirely from code.

![Job tracker](docs/tracker.png)

## How it fits together

Browser -> nginx (lab-1, port 80) -> Flask app (lab-1, port 5000) -> PostgreSQL (lab-2, port 5432)

| VM | Runs | Address | Memory | CPUs |
| --- | --- | --- | --- | --- |
| lab-1 | nginx, Flask app, Ansible, k3s server | 192.168.56.11 | 4 GB | 2 |
| lab-2 | PostgreSQL, k3s agent | 192.168.56.12 | 3 GB | 2 |

## Tools

Vagrant, Ansible, nginx, Python (Flask, gunicorn), PostgreSQL, Kubernetes (k3s)

## Requirements

- VirtualBox and Vagrant
- 7 GB of free memory, and 35 GB free on the drive that holds the VMs (an SSD if possible)

## Run it

Replace `ansible/vault.yml` with your own Ansible Vault file that sets `vault_db_password`. Then:

```
vagrant up
vagrant ssh lab-1
cd /vagrant/ansible
ansible-playbook -i inventory.yml jobtracker.yml --ask-vault-pass
```

Open http://192.168.56.11

## Why I built it this way

- **nginx in front of the app:** visitors only reach nginx, and the app listens on localhost, so nobody can connect to it directly from another machine.
- **Database on its own server:** it stays separate from the part visitors reach, and it only accepts connections from the app server.
- **Ansible Vault for the password:** the playbook needs the database password, and Vault encrypts it so it is never in GitHub as plain text.
- **Rebuild test:** I deleted both servers and rebuilt everything from this code, which showed that nothing depends on manual setup.

## The Kubernetes cluster

`vagrant up` also builds a two-node k3s cluster. The job tracker does not run on it yet.

1. Vagrant creates lab-2, then lab-1.
2. Vagrant installs Ansible on lab-1, so Windows does not need it.
3. Ansible turns off SSH password logins and limits log size on both VMs.
4. Ansible installs the k3s server on lab-1 and joins lab-2 to it.
5. The run ends only when both nodes report Ready.

Check it with `vagrant ssh lab-1 -c "kubectl get nodes -o wide"`.

## Remove it

```
vagrant destroy -f
```
