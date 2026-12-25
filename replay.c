#include "encoder.h"
#include <stdio.h>
#include <inttypes.h>

int main(void) {
    Encoder e = {0};
    int position = 0, a, b;
    unsigned i = 0;
    puts("sample,A,B,partial,event,position,skipped");
    while ((a=getchar()) != EOF) {
        b = getchar();
        int end = getchar();
        if (end == '\r') end = getchar();
        if ((a!='0' && a!='1') || (b!='0' && b!='1') ||
            (end!='\n' && end!=EOF) || i>=30000) {
            fprintf(stderr,"Invalid sample or length at row %u\n", i+1);
            return 2;
        }
        int event = update(&e, 2*(a-'0')+b-'0');
        position += event;
        printf("%u,%c,%c,%d,%d,%d,%" PRIu32 "\n",
               i++,a,b,e.partial,event,position,e.skipped);
    }
    return !i || ferror(stdin) || ferror(stdout);
}
