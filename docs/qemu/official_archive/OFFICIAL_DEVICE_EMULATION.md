# QEMU Device Emulation Overview
*Source: [Official QEMU Documentation](https://qemu-project.gitlab.io/qemu/system/device-emulation.html)*

## Common Terms

### Device Front End
A device front end is how a device is presented to the guest. The type of device presented should match the hardware that the guest operating system is expecting to see. All devices can be specified with the `--device` command line option.
- `qemu --device help`: List all aware devices.
- `qemu --device foo,help`: List options for device `foo`.

### Device Buses
Most devices exist on a BUS.
- `pci.0`: Generally the first PCI bus.
- To specify bus attachment: `--device foo,bus=pci.0,addr=0`.

### Device Back End
The back end describes how the data from the emulated device will be processed by QEMU.
- **Serial**: Backed by `--chardev` (file, socket, etc).
- **Storage**: Backed by `--blockdev` (qcow2, raw, etc).

### Device Pass Through
Device pass through is where the device is actually given access to the underlying hardware (e.g., exposing a single USB device on the host system to the guest or dedicating a video card in a PCI slot).
