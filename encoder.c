#include "encoder.h"

int update(Encoder *e, uint8_t ab) {
    /* Rank in the positive Gray cycle 00,01,11,10. */
    static const uint8_t phase[4] = {0,1,3,2};
    if (ab > 3) {
        e->ready = 0;
        e->partial = 0;
        ++e->skipped;
        return 0;
    }
    int step = (phase[ab] + 4 - e->previous) % 4;
    e->previous = phase[ab];
    if (!e->ready) {
        e->ready = 1;
        return 0;
    }
    if (step == 2) {
        ++e->skipped;
        e->partial = 0;
    } else if (step) {
        e->partial += step == 1 ? 1 : -1;
    }
    if (e->partial == 4 || e->partial == -4) {
        int event = e->partial / 4;
        e->partial = 0;
        return event;
    }
    return 0;
}
