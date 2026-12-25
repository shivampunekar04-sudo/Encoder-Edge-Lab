# Encoder Edge Lab

Can a knob turn forward while the counter goes backward? This C11 experiment shows what a quadrature decoder can recover from two pins and how sampling too slowly can fool it.

![Simulated encoder capture with a fault at sample 10](trace.svg)

## Run

Use Linux or WSL with Make, a C11 compiler, diff and Python 3.9+ (standard library).

```sh
make test
./replay < capture.txt
python3 scene.py --bounces 5 | ./replay
./replay < capture.txt | python3 plot.py > demo.svg
```

The CLI accepts one two-bit AB sample per line, up to 30,000 rows. It outputs CSV. The 15-sample demo reports +1 at sample 8, flags a jump from 01 to 10 at sample 10 and reports −1 at sample 14. Final position is zero with one ambiguous transition. The chart generator expects the original 15-row demonstration.

## Decode a turn

The positive cycle is 00 → 01 → 11 → 10 → 00. Each adjacent change adds or subtracts one quarter-cycle. Opposite moves cancel before a full cycle accumulates. Repeated samples do nothing. A two-bit change has two equally short explanations, so the decoder discards partial progress, increments the diagnostic counter and takes the new phase as its reference.

In firmware, zero-initialize an Encoder per shaft and pass simultaneous AB samples to update(). Accumulate its signed return value in a suitably sized position counter. Inputs outside 0–3 drop synchronization. The unsigned diagnostic counter wraps after 2³² faults. Mechanical detents need not correspond to full electrical cycles.

## Try to fool it

```sh
printf '00\n10\n11\n01\n00\n' | ./replay
```

This reports −1 with no fault. Write down three forward cycles and keep samples 0, 3, 6, 9 and 12. You get the same sequence. Capture every transition if direction matters. A partial reversal near a reporting boundary can also leave a temporary count bias. This is a full-cycle accumulator with no time-based debounce.

## Verification

The C harness enumerates all 4⁸ input strings. A separate transition table checks the diagnostic count and the identity between net phase travel and four times the emitted cycles plus the remainder within each valid segment. Six Python tests cover rotations from all phases, simulated bounce, stationary inputs, aliasing, invalid data and the CSV fixture.

All tests run on a host. No motor, physical encoder, interrupt latency or electrical noise immunity was tested.
