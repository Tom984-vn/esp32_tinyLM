/*
 * SPDX-FileCopyrightText: 2010-2022 Espressif Systems (Shanghai) CO LTD
 *
 * SPDX-License-Identifier: CC0-1.0
 */

#include <stdio.h>
#include <inttypes.h>
#include "sdkconfig.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_chip_info.h"
#include "esp_flash.h"
#include "esp_system.h"


// extern "C" {
//     void app_main(void);
// }

void app_main(void)
{
    int8_t quant_output_v;
    float output_v = 10.014;
    quant_output_v = (int8_t)output_v;
    printf("Gia tri sau khi ep kieu: %d\n", quant_output_v);
}
