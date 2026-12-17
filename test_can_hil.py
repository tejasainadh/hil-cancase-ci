import can
import pytest


BITRATE = 500000
CHANNEL = 0  # Vector CANcaseXL Channel 1 (0-indexed in python-can)




@pytest.fixture(scope="module")
def can_bus():
    """Open Vector CANcaseXL before tests and close cleanly afterward."""
    bus = can.Bus(interface="virtual", channel=CHANNEL)
    yield bus
    bus.shutdown()




def test_send_heartbeat_frame(can_bus):
    """Verify CANcaseXL can transmit a valid frame onto the bus."""
    tx_msg = can.Message(
        arbitration_id=0x210,
        data=[0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08],
        is_extended_id=False,
    )
    can_bus.send(tx_msg)
    rx_msg = can_bus.recv(timeout=1.0)



    assert rx_mg is not None, "Timeout: No CAN message received from IPC/ETM!"
    assert rx.arbitration_id == 0x210, f"Unexpected ID: {hex(rx.arbitration_id)}"
    assert list(rx_msg.data) == [0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08]
