#include "encoder.h"
#include <assert.h>
#include <stdio.h>

int main(void) {
    static const int delta[4][4] = {
        {0,1,-1,2}, {-1,0,2,1}, {1,2,0,-1}, {2,-1,1,0}
    };
    for (unsigned trace=0; trace<65536u; ++trace) {
        Encoder e = {0};
        int last = 0, net = 0, sent = 0;
        unsigned faults = 0;
        for (int i=0; i<8; ++i) {
            int now = (trace >> (2*i)) & 3;
            int d = i ? delta[last][now] : 0;
            last = now;
            if (d == 2) {
                ++faults;
                net = sent = 0;
            } else net += d;
            int event = update(&e, now);
            assert(event >= -1 && event <= 1);
            sent += event;
            assert(net == sent*4 + e.partial);
            assert(e.partial > -4 && e.partial < 4);
            assert(!event || e.partial == 0);
            assert(e.skipped == faults);
        }
    }
    Encoder e = {0};
    update(&e, 0);
    update(&e, 1);
    assert(!update(&e, 255) && !e.ready && !e.partial && e.skipped == 1);
    assert(!update(&e, 3) && e.ready && !e.partial);
    puts("65536 traces / 524288 samples passed");
}
