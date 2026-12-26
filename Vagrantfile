# Two Ubuntu VMs for the home lab.
# lab-2 is defined first so that it exists when Ansible runs on lab-1.

BOX = "bento/ubuntu-24.04"

NODES = [
  { name: "lab-2", ip: "192.168.56.12", memory: 3072, cpus: 2 },
  { name: "lab-1", ip: "192.168.56.11", memory: 4096, cpus: 2 },
]

Vagrant.configure("2") do |config|
  config.vm.box = BOX

  # Without this, every file looks executable inside the VM on a Windows host.
  config.vm.synced_folder ".", "/vagrant", mount_options: ["dmode=755", "fmode=644"]

  NODES.each do |node|
    config.vm.define node[:name] do |machine|
      machine.vm.hostname = node[:name]
      machine.vm.network "private_network", ip: node[:ip]

      machine.vm.provider "virtualbox" do |vb|
        vb.name = "homelab-#{node[:name]}"
        vb.memory = node[:memory]
        vb.cpus = node[:cpus]
      end

      next unless node[:name] == "lab-1"

      # Ansible on lab-1 logs in to lab-2 with the key Vagrant made for it.
      # SSH refuses keys that other users can read, so take a private copy.
      machine.vm.provision "lab-2 key", type: "shell", inline: <<~SHELL
        set -eu
        key=/vagrant/.vagrant/machines/lab-2/virtualbox/private_key
        if [ ! -f "$key" ]; then
          echo "lab-2 is not running yet. Run 'vagrant up' without a VM name." >&2
          exit 1
        fi
        install -o vagrant -g vagrant -m 600 "$key" /home/vagrant/.ssh/lab-2
      SHELL

      machine.vm.provision "ansible", type: "ansible_local" do |ansible|
        ansible.compatibility_mode = "2.0"
        ansible.playbook = "ansible/site.yml"
        ansible.inventory_path = "ansible/inventory.yml"
        ansible.limit = "all"
      end
    end
  end
end
