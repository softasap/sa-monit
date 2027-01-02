import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_monit_installed(host):
    monit = host.package('monit')

    assert monit.is_installed


def test_monit_config_layout(host):
    assert host.file('/etc/monit/conf-available').is_directory
    assert host.file('/etc/monit/conf-enabled').is_directory
    assert host.file('/etc/monit/conf-enabled/basic.conf').exists
