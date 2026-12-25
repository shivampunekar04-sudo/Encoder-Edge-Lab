#ifndef ENCODER_H
#define ENCODER_H
#include <stdint.h>

/* Zero-initialize. A and B must be sampled together. */
typedef struct {
    uint8_t previous, ready;
    int8_t partial;
    uint32_t skipped;
} Encoder;

/* Return signed completed cycles, or 0 for no event. */
int update(Encoder *e, uint8_t ab);
#endif
