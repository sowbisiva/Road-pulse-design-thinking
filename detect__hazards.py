#include <stdio.h>

int main(void) {
    int count = 0;
    int i;
    double area_ratio;
    double total_ratio = 0.0;

    printf("Road Pulse - Hazard Severity Logger (C Baseline)\n");
    printf("Enter number of detected regions: ");
    if (scanf("%d", &count) != 1 || count <= 0) {
        printf("Invalid count.\n");
        return 0;
    }

    for (i = 0; i < count; i++) {
        printf("Region %d area ratio (e.g. 0.015): ", i + 1);
        if (scanf("%lf", &area_ratio) != 1) {
            printf("Invalid input.\n");
            return 0;
        }
        total_ratio += area_ratio;

        if (area_ratio >= 0.03) {
            printf("  -> HIGH severity\n");
        } else if (area_ratio >= 0.009) {
            printf("  -> MEDIUM severity\n");
        } else {
            printf("  -> LOW severity\n");
        }
    }

    printf("Cumulative ratio: %.4f\n", total_ratio);
    return 0;
}
