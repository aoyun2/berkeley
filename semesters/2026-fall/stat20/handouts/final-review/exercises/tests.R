# Check the R exercises:  Rscript tests.R practice.R
# Every block runs in its setup's environment. A block whose expected output is
# fixed text is compared with the official output; the others only have to run.
invisible(tryCatch(Sys.setlocale("LC_CTYPE", "C.UTF-8"), warning = function(w) NULL))
suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(broom); library(patchwork); library(tidyr)})
options(width = 80)
pdf(NULL)
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "practice.R"
lines <- readLines(path, warn = FALSE)
expected <- jsonlite::fromJSON(r"-----[{
 "data-wrangling-1": "[1] 3.109126",
 "data-wrangling-2": "[1] 3.87",
 "data-wrangling-3": "# A tibble: 4 \u00d7 2\n  name            sleep_total\n  <chr>                 <dbl>\n1 Asian elephant          3.9\n2 Golden hamster         14.3\n3 Tiger                  15.8\n4 Giant armadillo        18.1",
 "data-wrangling-4": "# A tibble: 44 \u00d7 11\n  name                 genus      vore    order           conservation\n  <chr>                <chr>      <chr>   <chr>           <chr>       \n1 Little brown bat     Myotis     insecti Chiroptera      <NA>        \n2 Big brown bat        Eptesicus  insecti Chiroptera      lc          \n3 Thick-tailed opposum Lutreolina carni   Didelphimorphia lc          \n4 Giant armadillo      Priodontes insecti Cingulata       en          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>\n1        19.9       2         0.2     4.1  0.00025  0.01 \n2        19.7       3.9       0.117   4.3  0.0003   0.023\n3        19.4       6.6      NA       4.6 NA        0.37 \n4        18.1       6.1      NA       5.9  0.081   60    \n# \u2139 40 more rows",
 "data-wrangling-5": "# A tibble: 83 \u00d7 2\n  name                       sleep_minutes\n  <chr>                              <dbl>\n1 Cheetah                              726\n2 Owl monkey                          1020\n3 Mountain beaver                      864\n4 Greater short-tailed shrew           894\n# \u2139 79 more rows",
 "data-wrangling-6": "# A tibble: 5 \u00d7 2\n  vore    mean_sleep\n  <chr>        <dbl>\n1 carni        10.4 \n2 herbi         9.51\n3 insecti      14.9 \n4 omni         10.9 \n# \u2139 1 more row",
 "data-wrangling-7": "# A tibble: 1 \u00d7 1\n  mean_minutes\n         <dbl>\n1         571.",
 "data-wrangling-8": "# A tibble: 5 \u00d7 2\n  vore      n\n  <chr> <int>\n1 herbi    32\n2 omni     20\n3 carni    19\n4 <NA>      7\n# \u2139 1 more row",
 "data-wrangling-9": "# A tibble: 3 \u00d7 2\n  vore  sd_sleep\n  <chr>    <dbl>\n1 herbi     4.88\n2 carni     4.67\n3 omni      2.95",
 "data-wrangling-10": "# A tibble: 5 \u00d7 2\n  vore    mean_bodywt_g\n  <chr>           <dbl>\n1 herbi         733186.\n2 carni         153029.\n3 omni           22778.\n4 insecti         2288.\n# \u2139 1 more row",
 "data-wrangling-11": "# A tibble: 83 \u00d7 12\n  name                       genus      vore  order        conservation\n  <chr>                      <chr>      <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx   carni Carnivora    lc          \n2 Owl monkey                 Aotus      omni  Primates     <NA>        \n3 Mountain beaver            Aplodontia herbi Rodentia     nt          \n4 Greater short-tailed shrew Blarina    omni  Soricomorpha lc          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt bodywt_g\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>    <dbl>\n1        12.1      NA        NA      11.9 NA       50        50000\n2        17         1.8      NA       7    0.0155   0.48       480\n3        14.4       2.4      NA       9.6 NA        1.35      1350\n4        14.9       2.3       0.133   9.1  0.00029  0.019       19\n# \u2139 79 more rows",
 "data-wrangling-12": "# A tibble: 1 \u00d7 1\n  mean_sleep\n       <dbl>\n1       10.4",
 "data-wrangling-13": "# A tibble: 20 \u00d7 11\n  name                       genus      vore    order        conservation\n  <chr>                      <chr>      <chr>   <chr>        <chr>       \n1 Owl monkey                 Aotus      omni    Primates     <NA>        \n2 Greater short-tailed shrew Blarina    omni    Soricomorpha lc          \n3 Chinchilla                 Chinchilla herbi   Rodentia     domesticated\n4 Big brown bat              Eptesicus  insecti Chiroptera   lc          \n  sleep_total sleep_rem sleep_cycle awake brainwt bodywt\n        <dbl>     <dbl>       <dbl> <dbl>   <dbl>  <dbl>\n1        17         1.8      NA       7   0.0155   0.48 \n2        14.9       2.3       0.133   9.1 0.00029  0.019\n3        12.5       1.5       0.117  11.5 0.0064   0.42 \n4        19.7       3.9       0.117   4.3 0.0003   0.023\n# \u2139 16 more rows",
 "data-wrangling-14": "# A tibble: 39 \u00d7 11\n  name                       genus       vore  order        conservation\n  <chr>                      <chr>       <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx    carni Carnivora    lc          \n2 Owl monkey                 Aotus       omni  Primates     <NA>        \n3 Greater short-tailed shrew Blarina     omni  Soricomorpha lc          \n4 Northern fur seal          Callorhinus carni Carnivora    vu          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>\n1        12.1      NA        NA      11.9 NA       50    \n2        17         1.8      NA       7    0.0155   0.48 \n3        14.9       2.3       0.133   9.1  0.00029  0.019\n4         8.7       1.4       0.383  15.3 NA       20.5  \n# \u2139 35 more rows",
 "data-wrangling-15": "# A tibble: 83 \u00d7 10\n  name                       genus      vore  order        sleep_total sleep_rem\n  <chr>                      <chr>      <chr> <chr>              <dbl>     <dbl>\n1 Cheetah                    Acinonyx   carni Carnivora           12.1      NA  \n2 Owl monkey                 Aotus      omni  Primates            17         1.8\n3 Mountain beaver            Aplodontia herbi Rodentia            14.4       2.4\n4 Greater short-tailed shrew Blarina    omni  Soricomorpha        14.9       2.3\n  sleep_cycle awake  brainwt bodywt\n        <dbl> <dbl>    <dbl>  <dbl>\n1      NA      11.9 NA       50    \n2      NA       7    0.0155   0.48 \n3      NA       9.6 NA        1.35 \n4       0.133   9.1  0.00029  0.019\n# \u2139 79 more rows",
 "data-wrangling-16": "# A tibble: 83 \u00d7 11\n  name             genus         vore  order        conservation sleep_total\n  <chr>            <chr>         <chr> <chr>        <chr>              <dbl>\n1 African elephant Loxodonta     herbi Proboscidea  vu                   3.3\n2 Asian elephant   Elephas       herbi Proboscidea  en                   3.9\n3 Giraffe          Giraffa       herbi Artiodactyla cd                   1.9\n4 Pilot whale      Globicephalus carni Cetacea      cd                   2.7\n  sleep_rem sleep_cycle awake brainwt bodywt\n      <dbl>       <dbl> <dbl>   <dbl>  <dbl>\n1      NA            NA  20.7    5.71  6654 \n2      NA            NA  20.1    4.60  2547 \n3       0.4          NA  22.1   NA      900.\n4       0.1          NA  21.4   NA      800 \n# \u2139 79 more rows",
 "data-wrangling-17": "# A tibble: 83 \u00d7 2\n  name                       vore \n  <chr>                      <chr>\n1 Cheetah                    carni\n2 Owl monkey                 omni \n3 Mountain beaver            herbi\n4 Greater short-tailed shrew omni \n# \u2139 79 more rows",
 "data-wrangling-18": "# A tibble: 19 \u00d7 2\n  order        n_animals\n  <chr>            <int>\n1 Afrosoricida         1\n2 Artiodactyla         6\n3 Carnivora           12\n4 Cetacea              3\n# \u2139 15 more rows",
 "data-wrangling-19": "# A tibble: 32 \u00d7 11\n  name             genus      vore  order        conservation sleep_total\n  <chr>            <chr>      <chr> <chr>        <chr>              <dbl>\n1 Mountain beaver  Aplodontia herbi Rodentia     nt                  14.4\n2 Cow              Bos        herbi Artiodactyla domesticated         4  \n3 Three-toed sloth Bradypus   herbi Pilosa       <NA>                14.4\n4 Roe deer         Capreolus  herbi Artiodactyla lc                   3  \n  sleep_rem sleep_cycle awake brainwt bodywt\n      <dbl>       <dbl> <dbl>   <dbl>  <dbl>\n1       2.4      NA       9.6 NA        1.35\n2       0.7       0.667  20    0.423  600   \n3       2.2       0.767   9.6 NA        3.85\n4      NA        NA      21    0.0982  14.8 \n# \u2139 28 more rows",
 "data-wrangling-20": "# A tibble: 83 \u00d7 12\n  name                       genus      vore  order        conservation\n  <chr>                      <chr>      <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx   carni Carnivora    lc          \n2 Owl monkey                 Aotus      omni  Primates     <NA>        \n3 Mountain beaver            Aplodontia herbi Rodentia     nt          \n4 Greater short-tailed shrew Blarina    omni  Soricomorpha lc          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt sleep_fraction\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>          <dbl>\n1        12.1      NA        NA      11.9 NA       50              0.504\n2        17         1.8      NA       7    0.0155   0.48           0.708\n3        14.4       2.4      NA       9.6 NA        1.35           0.6  \n4        14.9       2.3       0.133   9.1  0.00029  0.019          0.621\n# \u2139 79 more rows",
 "data-wrangling-21": "# A tibble: 19 \u00d7 11\n  name                 genus    vore  order     conservation sleep_total\n  <chr>                <chr>    <chr> <chr>     <chr>              <dbl>\n1 Arctic fox           Vulpes   carni Carnivora <NA>                12.5\n2 Bottle-nosed dolphin Tursiops carni Cetacea   <NA>                 5.2\n3 Caspian seal         Phoca    carni Carnivora vu                   3.5\n4 Cheetah              Acinonyx carni Carnivora lc                  12.1\n  sleep_rem sleep_cycle awake brainwt bodywt\n      <dbl>       <dbl> <dbl>   <dbl>  <dbl>\n1      NA            NA  11.5  0.0445   3.38\n2      NA            NA  18.8 NA      173.  \n3       0.4          NA  20.5 NA       86   \n4      NA            NA  11.9 NA       50   \n# \u2139 15 more rows",
 "data-wrangling-22": "# A tibble: 83 \u00d7 11\n  name                       genus      vore  order        conservation\n  <chr>                      <chr>      <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx   carni Carnivora    lc          \n2 Owl monkey                 Aotus      omni  Primates     <NA>        \n3 Mountain beaver            Aplodontia herbi Rodentia     nt          \n4 Greater short-tailed shrew Blarina    omni  Soricomorpha lc          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>\n1         726      NA        NA      11.9 NA       50    \n2        1020       1.8      NA       7    0.0155   0.48 \n3         864       2.4      NA       9.6 NA        1.35 \n4         894       2.3       0.133   9.1  0.00029  0.019\n# \u2139 79 more rows",
 "data-wrangling-23": "# A tibble: 5 \u00d7 2\n  vore    n_animals\n  <chr>       <int>\n1 carni          19\n2 herbi          32\n3 insecti         5\n4 omni           20\n# \u2139 1 more row",
 "data-wrangling-24": "# A tibble: 83 \u00d7 11\n  name        genus         vore  order          conservation sleep_total\n  <chr>       <chr>         <chr> <chr>          <chr>              <dbl>\n1 Giraffe     Giraffa       herbi Artiodactyla   cd                   1.9\n2 Pilot whale Globicephalus carni Cetacea        cd                   2.7\n3 Horse       Equus         herbi Perissodactyla domesticated         2.9\n4 Roe deer    Capreolus     herbi Artiodactyla   lc                   3  \n  sleep_rem sleep_cycle awake brainwt bodywt\n      <dbl>       <dbl> <dbl>   <dbl>  <dbl>\n1       0.4          NA  22.1 NA       900. \n2       0.1          NA  21.4 NA       800  \n3       0.6           1  21.1  0.655   521  \n4      NA            NA  21    0.0982   14.8\n# \u2139 79 more rows",
 "data-wrangling-25": "# A tibble: 7 \u00d7 2\n  conservation mean_sleep\n  <chr>             <dbl>\n1 cd                 2.3 \n2 domesticated       7.58\n3 en                13.0 \n4 lc                11.4 \n# \u2139 3 more rows",
 "data-wrangling-26": "# A tibble: 1 \u00d7 1\n  max_sleep\n      <dbl>\n1      19.9",
 "data-wrangling-27": "# A tibble: 44 \u00d7 11\n  name                       genus      vore  order        conservation\n  <chr>                      <chr>      <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx   carni Carnivora    lc          \n2 Owl monkey                 Aotus      omni  Primates     <NA>        \n3 Mountain beaver            Aplodontia herbi Rodentia     nt          \n4 Greater short-tailed shrew Blarina    omni  Soricomorpha lc          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>\n1        12.1      NA        NA      11.9 NA       50    \n2        17         1.8      NA       7    0.0155   0.48 \n3        14.4       2.4      NA       9.6 NA        1.35 \n4        14.9       2.3       0.133   9.1  0.00029  0.019\n# \u2139 40 more rows",
 "data-wrangling-28": "# A tibble: 5 \u00d7 2\n  vore    mean_sleep\n  <chr>        <dbl>\n1 carni        10.4 \n2 herbi         9.51\n3 insecti      14.9 \n4 omni         10.9 \n# \u2139 1 more row",
 "data-wrangling-29": "# A tibble: 44 \u00d7 2\n  name                       sleep_total\n  <chr>                            <dbl>\n1 Cheetah                           12.1\n2 Owl monkey                        17  \n3 Mountain beaver                   14.4\n4 Greater short-tailed shrew        14.9\n# \u2139 40 more rows",
 "data-wrangling-30": "# A tibble: 83 \u00d7 12\n  name                       genus      vore  order        conservation\n  <chr>                      <chr>      <chr> <chr>        <chr>       \n1 Cheetah                    Acinonyx   carni Carnivora    lc          \n2 Owl monkey                 Aotus      omni  Primates     <NA>        \n3 Mountain beaver            Aplodontia herbi Rodentia     nt          \n4 Greater short-tailed shrew Blarina    omni  Soricomorpha lc          \n  sleep_total sleep_rem sleep_cycle awake  brainwt bodywt sleep_minutes\n        <dbl>     <dbl>       <dbl> <dbl>    <dbl>  <dbl>         <dbl>\n1        12.1      NA        NA      11.9 NA       50               726\n2        17         1.8      NA       7    0.0155   0.48           1020\n3        14.4       2.4      NA       9.6 NA        1.35            864\n4        14.9       2.3       0.133   9.1  0.00029  0.019           894\n# \u2139 79 more rows",
 "data-wrangling-31": "# A tibble: 9,804 \u00d7 10\n  carat cut     color clarity depth table price     x     y     z\n  <dbl> <ord>   <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Ideal   E     SI2      61.5    55   326  3.95  3.98  2.43\n2  0.21 Premium E     SI1      59.8    61   326  3.89  3.84  2.31\n3  0.23 Good    E     VS1      56.9    65   327  4.05  4.07  2.31\n4  0.29 Premium I     VS2      62.4    58   334  4.2   4.23  2.63\n# \u2139 9,800 more rows",
 "data-wrangling-32": "# A tibble: 40,149 \u00d7 10\n  carat cut       color clarity depth table price     x     y     z\n  <dbl> <ord>     <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Ideal     E     SI2      61.5    55   326  3.95  3.98  2.43\n2  0.23 Good      E     VS1      56.9    65   327  4.05  4.07  2.31\n3  0.31 Good      J     SI2      63.3    58   335  4.34  4.35  2.75\n4  0.24 Very Good J     VVS2     62.8    57   336  3.94  3.96  2.48\n# \u2139 40,145 more rows",
 "data-wrangling-33": "# A tibble: 17,502 \u00d7 10\n  carat cut       color clarity depth table price     x     y     z\n  <dbl> <ord>     <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  1.17 Very Good J     I1       60.2    61  2774  6.83  6.9   4.13\n2  1.01 Premium   F     I1       61.8    60  2781  6.39  6.36  3.94\n3  1.01 Fair      E     I1       64.5    58  2788  6.29  6.21  4.03\n4  1.01 Premium   H     SI2      62.7    59  2788  6.31  6.22  3.93\n# \u2139 17,498 more rows",
 "data-wrangling-34": "# A tibble: 12,258 \u00d7 10\n  carat cut       color clarity depth table price     x     y     z\n  <dbl> <ord>     <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.29 Premium   I     VS2      62.4    58   334  4.2   4.23  2.63\n2  0.22 Fair      E     VS2      65.1    61   337  3.87  3.78  2.49\n3  0.23 Very Good E     VS2      63.8    55   352  3.85  3.92  2.48\n4  0.3  Very Good J     VS2      62.2    57   357  4.28  4.3   2.67\n# \u2139 12,254 more rows",
 "data-wrangling-35": "# A tibble: 36,354 \u00d7 10\n  carat cut       color clarity depth table price     x     y     z\n  <dbl> <ord>     <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.7  Ideal     E     SI1      62.5    57  2757  5.7   5.72  3.57\n2  0.86 Fair      E     SI2      55.1    69  2757  6.45  6.33  3.52\n3  0.7  Ideal     G     VS2      61.6    56  2757  5.7   5.67  3.5 \n4  0.71 Very Good E     VS2      62.4    57  2759  5.68  5.73  3.56\n# \u2139 36,350 more rows",
 "data-wrangling-36": "# A tibble: 17,674 \u00d7 10\n  carat cut     color clarity depth table price     x     y     z\n  <dbl> <ord>   <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Ideal   E     SI2      61.5    55   326  3.95  3.98  2.43\n2  0.21 Premium E     SI1      59.8    61   326  3.89  3.84  2.31\n3  0.23 Good    E     VS1      56.9    65   327  4.05  4.07  2.31\n4  0.29 Premium I     VS2      62.4    58   334  4.2   4.23  2.63\n# \u2139 17,670 more rows",
 "data-wrangling-37": "# A tibble: 3,883 \u00d7 10\n  carat cut     color clarity depth table price     x     y     z\n  <dbl> <ord>   <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Ideal   E     SI2      61.5    55   326  3.95  3.98  2.43\n2  0.21 Premium E     SI1      59.8    61   326  3.89  3.84  2.31\n3  0.23 Good    E     VS1      56.9    65   327  4.05  4.07  2.31\n4  0.29 Premium I     VS2      62.4    58   334  4.2   4.23  2.63\n# \u2139 3,879 more rows",
 "data-wrangling-38": "# A tibble: 14,010 \u00d7 10\n  carat cut     color clarity depth table price     x     y     z\n  <dbl> <ord>   <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Ideal   E     SI2      61.5    55   326  3.95  3.98  2.43\n2  0.21 Premium E     SI1      59.8    61   326  3.89  3.84  2.31\n3  0.29 Premium I     VS2      62.4    58   334  4.2   4.23  2.63\n4  0.23 Ideal   J     VS1      62.8    56   340  3.93  3.9   2.46\n# \u2139 14,006 more rows",
 "data-wrangling-39": "# A tibble: 1,221 \u00d7 10\n  carat cut   color clarity depth table price     x     y     z\n  <dbl> <ord> <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  0.23 Good  E     VS1      56.9    65   327  4.05  4.07  2.31\n2  0.31 Good  J     SI2      63.3    58   335  4.34  4.35  2.75\n3  0.22 Fair  E     VS2      65.1    61   337  3.87  3.78  2.49\n4  0.3  Good  J     SI1      64      55   339  4.25  4.28  2.73\n# \u2139 1,217 more rows",
 "data-wrangling-40": "# A tibble: 11,688 \u00d7 10\n  carat cut       color clarity depth table price     x     y     z\n  <dbl> <ord>     <ord> <ord>   <dbl> <dbl> <int> <dbl> <dbl> <dbl>\n1  1.17 Very Good J     I1       60.2    61  2774  6.83  6.9   4.13\n2  1.01 Premium   H     SI2      62.7    59  2788  6.31  6.22  3.93\n3  1.05 Very Good J     SI2      63.2    56  2789  6.49  6.45  4.09\n4  1.05 Fair      J     SI2      65.8    59  2789  6.41  6.27  4.18\n# \u2139 11,684 more rows",
 "data-wrangling-41": "# A tibble: 26 \u00d7 4\n  manufacturer model        cty   hwy\n  <chr>        <chr>      <int> <int>\n1 volkswagen   jetta         33    44\n2 volkswagen   new beetle    35    44\n3 volkswagen   new beetle    29    41\n4 toyota       corolla       28    37\n# \u2139 22 more rows",
 "data-wrangling-42": "# A tibble: 3 \u00d7 4\n  species mean_height_cm mean_mass_kg n_characters\n  <chr>            <dbl>        <dbl>        <int>\n1 Droid             131.         69.8            6\n2 Human             178          81.3           35\n3 Wookiee           231         124              2",
 "data-wrangling-44": "# A tibble: 5 \u00d7 4\n  state n_counties total_pop_millions mean_county_poverty_pct\n  <chr>      <int>              <dbl>                   <dbl>\n1 IL            28               9.57                    9.56\n2 IN            37               3.96                    9.59\n3 MI            25               7.70                   11.3 \n4 OH            40               8.91                   11.5 \n# \u2139 1 more row",
 "coding-probability-1": "[1] 0.21875",
 "coding-probability-2": "[1] 0.3503893",
 "coding-probability-3": "[1] 0.1251781",
 "coding-probability-4": "[1] 0.6491608",
 "coding-probability-5": "[1] 0.0625 0.2500 0.3750 0.2500 0.0625",
 "coding-probability-6": "[1] 0.3296703",
 "coding-probability-7": "[1] 0.9583156",
 "coding-probability-8": "[1] 0.6698833",
 "coding-probability-12": "[1] 0.04978707\n[1] 0.4231901",
 "coding-probability-13": " [1] \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\" \"X\"\n[20] \"X\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\" \"O\"\n[39] \"O\" \"O\"",
 "finals-r-drills-1": "[1] 30",
 "finals-r-drills-2": "3800 3650 5000 | 19 17 15",
 "finals-r-drills-3": "43.2 blue",
 "finals-r-drills-4": "6 5 14 0.26272",
 "finals-r-drills-5": "0.127548 0.105469",
 "finals-r-drills-6": "0.086 0.088",
 "finals-r-drills-7": "4 gpa,units,standingJunior,standingSoph",
 "finals-r-drills-8": "6 0.5905,0.7597"
}]-----")
starters <- jsonlite::fromJSON(r"-----[{
 "coding-basics-1": "# Write your code here",
 "coding-basics-2": "# Write your code here",
 "coding-basics-3": "# Write your code here",
 "coding-basics-4": "# Write your code here",
 "coding-basics-5": "# Write your code here",
 "coding-basics-6": "pets <- data.frame(\n  name = __________,\n  age = __________,\n  species = __________\n)",
 "coding-basics-7": "# Write your code here",
 "coding-basics-8": "# Write your code here",
 "coding-basics-9": "# Write your code here",
 "coding-basics-10": "# Write your code here",
 "coding-basics-11": "addup <- function(a, b) {\n  total <- a + b\n  return(total)\n}\n\naddup(7, 10)\naddup(2.4, 3.1)",
 "coding-basics-12": "power <- function(base, exponent) {\n  return(base ^ exponent)\n}\n\npower(10, 2)\npower(2, 4)",
 "coding-basics-13": "sayhi <- function() {\n  print(\"Hi!\")\n}\n\nsayhi()",
 "summarization-code-1": "# Open the help page and inspect the data",
 "summarization-code-2": "# Write your code here",
 "summarization-code-3": "# Write your code here",
 "summarization-code-4": "# Write your code here",
 "summarization-code-5": "# Write your code here",
 "summarization-code-6": "# Open the help page and inspect the data",
 "summarization-code-7": "# Write your code here",
 "summarization-code-8": "# Write your code here",
 "summarization-code-9": "# Write your code here",
 "summarization-code-10": "# Write your code here",
 "summarization-code-11": "# Open the help page and inspect the data",
 "summarization-code-12": "# Write your code here",
 "summarization-code-13": "# Write your code here",
 "summarization-code-14": "# Write your code here",
 "summarization-code-15": "# Write your code here",
 "summarization-code-16": "# Open the help page and inspect the data",
 "summarization-code-17": "# Write your code here",
 "summarization-code-18": "# Write your code here",
 "summarization-code-19": "# Write your code here",
 "summarization-code-20": "# Write your code here",
 "summarization-code-21": "# Open the help page and inspect the data",
 "summarization-code-22": "# Write your code here",
 "summarization-code-23": "# Write your code here",
 "summarization-code-24": "# Write your code here",
 "summarization-code-25": "# Write your code here",
 "data-wrangling-1": "numbers = c(4, 9, 16)\n\n# Write your code here.",
 "data-wrangling-2": "numbers = c(2, 5, 8, 11)\n\n# Write your code here.",
 "data-wrangling-3": "# Write your code here.",
 "data-wrangling-4": "# Write your code here.",
 "data-wrangling-5": "# Write your code here.",
 "data-wrangling-6": "# Write your code here.",
 "data-wrangling-7": "# Write your code here.",
 "data-wrangling-8": "# Write your code here.",
 "data-wrangling-9": "# Write your code here.",
 "data-wrangling-10": "# Write your code here.",
 "data-wrangling-11": "msleep |>\n    ______(bodywt_g = bodywt * 1000)",
 "data-wrangling-12": "msleep |>\n    ______(mean_sleep = mean(sleep_total))",
 "data-wrangling-13": "msleep |>\n    ______(bodywt < 1 & sleep_total > 12)",
 "data-wrangling-14": "msleep |>\n    ______(vore %in% c(\"carni\", \"omni\"))",
 "data-wrangling-15": "msleep |>\n    ______(-conservation)",
 "data-wrangling-16": "msleep |>\n    ______(desc(bodywt))",
 "data-wrangling-17": "msleep |>\n    ______(name, vore)",
 "data-wrangling-18": "msleep |>\n    ______(order) |>\n    summarize(n_animals = n())",
 "data-wrangling-19": "msleep |>\n    ______(vore == \"herbi\")",
 "data-wrangling-20": "msleep |>\n    ______(sleep_fraction = sleep_total / 24)",
 "data-wrangling-21": "msleep |>\n    filter(vore == \"carni\") |>\n    ______(name)",
 "data-wrangling-22": "msleep |>\n    ______(sleep_total = sleep_total * 60)",
 "data-wrangling-23": "msleep |>\n    group_by(vore) |>\n    ______(n_animals = n())",
 "data-wrangling-24": "msleep |>\n    ______(sleep_total)",
 "data-wrangling-25": "msleep |>\n    ______(conservation) |>\n    summarize(mean_sleep = mean(sleep_total))",
 "data-wrangling-26": "msleep |>\n    ______(max_sleep = max(sleep_total))",
 "data-wrangling-27": "msleep |>\n    ______(sleep_total > 10)",
 "data-wrangling-28": "msleep |>\n    ______(vore) |>\n    summarize(mean_sleep = mean(sleep_total))",
 "data-wrangling-29": "msleep |>\n    filter(sleep_total > 10) |>\n    ______(name, sleep_total)",
 "data-wrangling-30": "msleep |>\n    ______(sleep_minutes = sleep_total * 60)",
 "data-wrangling-31": "diamonds |>\n    filter(______)",
 "data-wrangling-32": "diamonds |>\n    filter(______)",
 "data-wrangling-33": "diamonds |>\n    filter(______)",
 "data-wrangling-34": "diamonds |>\n    filter(______)",
 "data-wrangling-35": "diamonds |>\n    filter(______)",
 "data-wrangling-36": "diamonds |>\n    filter(______)",
 "data-wrangling-37": "diamonds |>\n    filter(______)",
 "data-wrangling-38": "diamonds |>\n    filter(______)",
 "data-wrangling-39": "diamonds |>\n    filter(______)",
 "data-wrangling-40": "diamonds |>\n    filter(______)",
 "data-wrangling-41": "# Start your pipeline with mpg.\n# Write your code here.",
 "data-wrangling-42": "# Start your pipeline with starwars.\n# Write your code here.",
 "data-wrangling-43": "# Start your pipeline with economics.\n# Write your code here.",
 "data-wrangling-44": "# Start your pipeline with midwest.\n# Write your code here.",
 "data-wrangling-45": "# Start your pipeline with txhousing.\n# Write your code here.",
 "coding-probability-1": "# Write your code here.",
 "coding-probability-2": "# Write your code here.",
 "coding-probability-3": "# Write your code here.",
 "coding-probability-4": "# Write your code here.",
 "coding-probability-5": "# Write your code here.",
 "coding-probability-6": "# Write your code here.",
 "coding-probability-7": "# Write your code here.",
 "coding-probability-8": "# Write your code here.",
 "coding-probability-9": "dhyper(2, m = 5, n = 15, k = 4)",
 "coding-probability-10": "# Write your code here.",
 "coding-probability-11": "# Write your code here.",
 "coding-probability-12": "# Write your code here.",
 "coding-probability-13": "# Write your code here.",
 "coding-probability-14": "rep(1:3, times = 2)\nrep(1:3, each = 2)",
 "coding-probability-15": "# Write your code here.",
 "coding-probability-16": "# Write your code here.",
 "coding-probability-17": "# Write your code here.",
 "coding-probability-18": "# Write your code here.",
 "coding-probability-19": "# Write your code here.",
 "coding-probability-20": "# Write your code here.",
 "coding-probability-21": "# Write your code here.",
 "coding-probability-22": "# Write your code here.",
 "coding-probability-23": "# Write your code here.",
 "coding-probability-24": "# Write your code here.",
 "coding-probability-25": "# Write your code here.",
 "coding-probability-26": "# Write your code here.",
 "coding-probability-27": "# Write your code here.",
 "coding-probability-28": "# Write your code here.",
 "prediction-case-studies-1": "# You can do your math right here in R, or with a calculator,\n# or on paper, etc. Your choice.",
 "prediction-case-studies-3": "model <- YOUR CODE HERE\nmodel  # Just to confirm we got the right results",
 "prediction-case-studies-4": "icecream <- YOUR CODE HERE\n\nhead(icecream)  # Show the first few rows to check if it worked",
 "prediction-case-studies-5": "# Write your code here.",
 "prediction-case-studies-6": "# Write your code here.",
 "prediction-case-studies-7": "# You can do your math right here in R, or with a calculator,\n# or on paper, etc. Your choice.",
 "prediction-case-studies-8": "",
 "prediction-case-studies-9": "model <- YOUR CODE HERE\nmodel  # Just to confirm we got the right results",
 "prediction-case-studies-10": "driving <- YOUR CODE HERE\n\nhead(driving)  # Show the first few rows to check if it worked",
 "prediction-case-studies-11": "# Write your code here.",
 "prediction-case-studies-12": "# Write your code here.",
 "prediction-case-studies-13": "# You can do your math right here in R, or with a calculator,\n# or on paper, etc. Your choice.",
 "prediction-case-studies-15": "model <- YOUR CODE HERE\nmodel  # Just to confirm we got the right results",
 "prediction-case-studies-16": "cars <- YOUR CODE HERE\n\nhead(cars)  # Show the first few rows to check if it worked",
 "prediction-case-studies-17": "# Write your code here.",
 "prediction-case-studies-18": "# Write your code here.",
 "prediction-case-studies-19": "# You can do your math right here in R, or with a calculator,\n# or on paper, etc. Your choice.",
 "prediction-case-studies-20": "",
 "prediction-case-studies-21": "model <- YOUR CODE HERE\nmodel  # Just to confirm we got the right results",
 "prediction-case-studies-22": "gym <- YOUR CODE HERE\n\nhead(gym)  # Show the first few rows to check if it worked",
 "prediction-case-studies-23": "# Write your code here.",
 "prediction-case-studies-24": "# Write your code here.",
 "prediction-case-studies-25": "# You can do your math right here in R, or with a calculator,\n# or on paper, etc. Your choice.",
 "prediction-case-studies-27": "model <- YOUR CODE HERE\nmodel  # Just to confirm we got the right results",
 "prediction-case-studies-28": "apartments <- YOUR CODE HERE\n\nhead(apartments)  # Show the first few rows to check if it worked",
 "prediction-case-studies-29": "# Write your code here.",
 "prediction-case-studies-30": "# Write your code here.",
 "prediction-extra-practice-1": "# Write your code here.\n\n\nhead(train)\nhead(test)",
 "prediction-extra-practice-2": "# Write your code here.",
 "prediction-extra-practice-3": "# Write your code here.",
 "prediction-extra-practice-4": "# Write your code here.",
 "prediction-extra-practice-5": "# Write your code here.",
 "prediction-extra-practice-6": "# Write your code here.",
 "prediction-extra-practice-7": "# Write your code here.",
 "prediction-extra-practice-8": "# Write your code here.",
 "prediction-extra-practice-9": "# Write your code here.",
 "prediction-extra-practice-10": "# Write your code here.\n\n\nhead(train)",
 "prediction-extra-practice-11": "# Write your code here.",
 "prediction-extra-practice-12": "# Write your code here.",
 "prediction-extra-practice-13": "# Write your code here.",
 "prediction-extra-practice-14": "# Write your code here.",
 "prediction-extra-practice-15": "model_X_2 <- glm(Y ~ X_2, data = train, family = \"binomial\")\ntest_hat <- mutate(test, Y_hat = predict(model_X_2, newdata = test, type = \"response\"))\nhead(test_hat)",
 "prediction-extra-practice-16": "# Write your code here.",
 "prediction-extra-practice-17": "# Write your code here.",
 "prediction-extra-practice-18": "# Write your code here.",
 "prediction-extra-practice-19": "# Write your code here.",
 "causation-extra-practice-1": "# Write your code here.",
 "causation-extra-practice-2": "# Write your code here.",
 "causation-extra-practice-3": "# Write your code here.",
 "finals-r-drills-1": "commuters_df |>\n  ____ |>\n  ____ |>\n  ____ |>\n  pull(avg)",
 "finals-r-drills-2": "med_tbl <- arrange(\n  summarize(____, med_mass = ____),\n  ____\n)\nsorted_tbl <- ____\ncat(med_tbl$med_mass, \"|\", head(sorted_tbl$height, 3), \"\\n\")",
 "finals-r-drills-3": "ans <- penguins_small |>\n  filter(____) |>\n  summarize(avg = ____)\np <- ggplot(penguins_small, aes(x = bill_length_mm, y = body_mass_g)) +\n  ____\ncat(round(ans$avg, 2), p$layers[[1]]$aes_params$colour, \"\\n\")",
 "finals-r-drills-4": "set.seed(20)\nd4_prod <- ____\nd6_sum  <- ____\ncalls25 <- ____\np_ge_2  <- ____\ncat(d4_prod, d6_sum, calls25, round(p_ge_2, 5), \"\\n\")",
 "finals-r-drills-5": "p_hyp  <- ____\np_geom <- ____\ncat(round(p_hyp, 6), round(p_geom, 6), \"\\n\")",
 "finals-r-drills-6": "p_coffee <- null_dist_coffee |> ____ |> pull(p_val)\np_trial  <- null_dist_trial  |> ____ |> pull(p_val)\ncat(round(p_coffee, 4), round(p_trial, 4), \"\\n\")",
 "finals-r-drills-7": "X <- ____\ncat(ncol(X), paste(colnames(X), collapse = \",\"), \"\\n\")",
 "finals-r-drills-8": "m1 <- lm(____, data = ad_train)\nm2 <- glm(____, data = ad_train, family = \"binomial\")\np_hat <- predict(m2, newdata = ad_test, ____)\ncat(length(coef(m1)), paste(round(p_hat, 4), collapse = \",\"), \"\\n\")"
}]-----")
norm <- function(s) {
  s <- gsub("×", "x", gsub("\r", "", s))
  s <- sub("[[:space:]]+$", "", strsplit(paste(s, collapse = "\n"), "\n")[[1]])
  paste(s[nzchar(s)], collapse = "\n")
}
marks <- grep("^# (====|----) ", lines)
envs <- list(global = globalenv())
counts <- c(pass = 0, fail = 0, error = 0, ran = 0, todo = 0)
for (i in seq_along(marks)) {
  start <- marks[i]
  stop_ <- if (i < length(marks)) marks[i + 1] - 1 else length(lines)
  hdr <- lines[start]
  body <- paste(lines[seq_len(stop_ - start) + start], collapse = "\n")
  if (startsWith(hdr, "# ---- setup ")) {
    name <- sub("^# ---- setup (.*) ----$", "\\1", hdr)
    if (is.null(envs[[name]])) envs[[name]] <- new.env(parent = globalenv())
    eval(parse(text = gsub("library\\(tidyverse\\)", "library(dplyr); library(ggplot2); library(tidyr)", body)), envir = envs[[name]])
    next
  }
  key <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\1", hdr)
  name <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\2", hdr)
  env <- if (is.null(envs[[name]])) envs$global else envs[[name]]
  code <- paste(grep("^#", strsplit(body, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n")
  starter <- starters[[key]]
  unchanged <- !is.null(starter) && norm(code) == norm(paste(grep("^#", strsplit(starter, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n"))
  if (!nzchar(norm(code)) || unchanged || grepl("YOUR CODE|_{3,}|\\.\\.\\.", code)) {
    counts["todo"] <- counts["todo"] + 1
    next
  }
  got <- tryCatch(paste(capture.output(source(textConnection(code), local = env, print.eval = TRUE, echo = FALSE)), collapse = "\n"),
                  error = function(e) structure(conditionMessage(e), class = "err"))
  if (inherits(got, "err")) {
    counts["error"] <- counts["error"] + 1
    cat(sprintf("ERROR  %s: %s\n", key, got))
  } else if (!is.null(expected[[key]])) {
    ok <- norm(got) == norm(expected[[key]])
    counts[if (ok) "pass" else "fail"] <- counts[if (ok) "pass" else "fail"] + 1
    if (!ok) cat(sprintf("WRONG  %s: the output differs from the official output\n", key))
  } else {
    counts["ran"] <- counts["ran"] + 1
  }
}
cat(sprintf("%d match the official output, %d differ, %d errors, %d ran (no fixed output to compare), %d not attempted\n",
            counts["pass"], counts["fail"], counts["error"], counts["ran"], counts["todo"]))
