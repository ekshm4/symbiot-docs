# Install and connect the GPT Agent on another PC

This guide describes the current symbiot-gpt implementation. The Agent-only package does not need the desktop, GTK or WebKit. Install an
Agent on each Linux computer you want to monitor; run the desktop on your control
computer. Every Agent keeps its own encrypted data and persistent identity.

## Build and install

Clone only the Agent branch when building on a computer that does not need the desktop source:

~~~sh
git clone --single-branch --branch gpt/standalone-agent https://github.com/ekshm4/symbiot.git symbiot-gpt-agent
cd symbiot-gpt-agent
~~~

This branch is a copy of the Agent from `gpt/frontend-replacement`; it does not move or remove the Agent from that branch. Its package includes the Agent and CLI, not the desktop App.

Build the probes and Agent in this GPT checkout:

~~~sh
cd agent/symbiotd-ebpf
cargo +nightly build --release
cd ../symbiotd
cargo build --release --features ebpf
cd ../..
python3 packaging/gpt/build.py
~~~

The packaging machine needs Rust build tools, the nightly eBPF toolchain, Debian
package tools including `dpkg-shlibdeps` (`dpkg-dev`), and the eBPF build
dependencies listed by the workspace. The builder derives runtime shared-library
dependencies from the produced binaries and fails if Debian package metadata is
missing; it does not assume that libc is the only runtime dependency.

For an explicit development package use the debug Agent build and
python3 packaging/gpt/build.py --debug. Packages appear under target/gpt-packages.
The package records the actual ELF libc requirement. Only this PC is verified;
use the same architecture and a compatible libc, or build on the target system.

Copy the package to the monitored computer, then install it there:

~~~sh
sudo apt install ./symbiot-gpt-agent_VERSION_ARCH.deb
sudo usermod -aG symbiot-gpt YOUR_ACCOUNT
~~~

Log out and back in after adding the account. The symbiot-gpt group grants trusted
owner access to the Agent, including plan confirmations. It is not a viewer role.

~~~sh
symbiot-gpt status
symbiot-gpt doctor
symbiot-gpt events tail
sudo systemctl status symbiot-gpt-agent
~~~

The installed executable can also run directly as
/usr/lib/symbiot-gpt/symbiotd --gpt. The systemd service supplies runtime
directories, capability limits and restart handling; direct startup needs the
same directories and appropriate privileges. Kernel probe failures are reported
in module health and fall back explicitly rather than claiming successful capture.

## Connect another PC to the main desktop

Each monitored Linux PC runs its own Agent and keeps its own encrypted data. The main desktop opens an encrypted OpenSSH session directly to the selected PC. SSH carries Agent RPC over standard input and output to the installed relay. There is no central manager, reverse tunnel, Agent TCP listener, or Agent port to expose.

### On each PC you want to monitor

1. Copy the Agent package built above to that PC. From the main PC, for example:

   ~~~sh
   scp target/gpt-packages/symbiot-gpt-agent_VERSION_ARCH.deb USER@REMOTE_IP:~/
   ~~~

   Replace VERSION_ARCH, USER and REMOTE_IP. The package architecture and libc requirement must match the remote PC.
2. On the remote PC, install the package and grant your trusted SSH account Agent access:

   ~~~sh
   sudo apt install ./symbiot-gpt-agent_VERSION_ARCH.deb
   sudo usermod -aG symbiot-gpt USER
   sudo systemctl enable --now symbiot-gpt-agent
   ~~~

   Log out and sign in again so the group change takes effect. Membership in symbiot-gpt grants owner-level access, including action confirmations.
3. If the remote PC does not already accept SSH, install and enable OpenSSH server. On Debian/Ubuntu:

   ~~~sh
   sudo apt install openssh-server
   sudo systemctl enable --now ssh
   ~~~

   Allow the SSH port through that PC's firewall as appropriate for your network. Do not expose the Agent socket.
4. Check the Agent locally on the remote PC:

   ~~~sh
   sudo systemctl status symbiot-gpt-agent
   symbiot-gpt status
   symbiot-gpt doctor
   id -nG
   test -S /run/symbiot-gpt/symbiotd.sock && echo socket-ok
   ~~~

   The group list must include symbiot-gpt and the socket check should print socket-ok. Doctor and module health show degraded capture or kernel-probe failures.

### On the main PC

1. Set up SSH key login to USER@REMOTE_IP. Verify the remote host-key fingerprint through a trusted channel before accepting it. The desktop uses strict host-key checking and will not accept an unknown or changed key for you. Test noninteractive access:

   ~~~sh
   ssh -F /dev/null -o BatchMode=yes -o StrictHostKeyChecking=yes -p 22 USER@REMOTE_IP 'id -nG; test -S /run/symbiot-gpt/symbiotd.sock && echo socket-ok'
   ~~~

   Replace 22 if needed. You should see symbiot-gpt among the groups and socket-ok. The app ignores custom SSH configuration and aliases (-F /dev/null); use a default OpenSSH key or load your chosen key into ssh-agent. Resolve password or host-key prompts in OpenSSH first.
2. In **Settings → General → Monitoring → Computers & connection → Add a computer**, add the remote PC's name, actual hostname or IP, SSH account and port. Save, then choose **Connect**. Saving alone does not connect. Use the machine menu to switch between that PC and This PC.
3. Check the selected machine's name and SSH identity before reviewing data or confirming an action. Each Agent owns its events, plans and audit records. The desktop keeps the assistant conversation locally for each machine.

The app runs only /usr/lib/symbiot-gpt/symbiotd --relay remotely. That relay opens /run/symbiot-gpt/symbiotd.sock; it does not start another Agent. The SSH account's Unix-socket permissions still apply. The main PC's private temporary socket is removed when the connection closes.

Changing machines clears displayed observations and screen context, then restores that machine's locally saved assistant conversation. Conversations persist across pages and app restarts and can be cleared in Settings; they are not exported. Native RPC requests and event pushes are scoped to a connection generation. Plans retain their originating Agent identity, confirmation names the target machine, and SSH confirmations are audited as human:ssh-app.

### If it does not connect

- **Unknown or changed host key:** verify the fingerprint out of band, then correct OpenSSH's trust record yourself. The app will not override it.
- **Permission denied:** check key login with the command above, then check id -nG after a fresh login. Group changes do not affect an existing SSH session.
- **Relay or socket error:** verify the package is installed, the remote symbiot-gpt-agent service is running, and the socket exists. Run symbiot-gpt doctor on that PC.
- **Timeout:** check the remote address, SSH port, SSH service, firewall and VPN reachability. Only SSH needs to be reachable.
- **Connected but no observations:** check capture health and activity on the selected PC. The relay cannot create events that the Agent has not captured.

Custom SSH aliases, jump hosts, password prompts, reverse tunnels and direct TLS pairing are not implemented in this connection form. Keys and host trust remain with OpenSSH; passwords/private keys are never stored in the app. To revoke access, revoke the SSH key or Agent group membership on that computer. Forget only removes a saved desktop entry. Finish or close a running local terminal command before switching machines. The interactive terminal belongs to This PC; select it and run ssh normally for an interactive remote shell.

For backup and recovery, see the GPT checkout guide at symbiot-gpt/docs/standalone-agent.md.
