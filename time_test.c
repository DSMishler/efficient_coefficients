#include <stdio.h>
#include <sys/time.h>


int main(void)
{
   printf("time testing!\n");
   struct timeval t;

   gettimeofday(&t, NULL);

   double time = t.tv_sec + t.tv_usec/1000000.0;

   printf("time %lf\n", time);

   return 0;
}
