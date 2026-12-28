---
title: Các bảng
source: content/M1-polymer-chemistry/99-back/02-m1-tables.md
source_hash: 6d79f6bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những công thức và những con số trở lại ở nhiều chương. Công thức nào cũng có điều kiện để nó đúng, và con số nào cũng có nguồn.

## Các công thức và khi nào chúng đúng {#sec:m1-table-formulas}

Hãy đọc cột cuối trước. Phần tóm tắt của các chương có nhiều công thức hơn bảng này.

### Một mạch và một đám đông

| Công thức | Số | Nó đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $M = xM_0$ | @eq:gnt-mass | hai đầu mạch nhỏ so với cả mạch |
| $M_\mathrm{n} = \sum N_iM_i/\sum N_i$ | @eq:avg-mn | luôn luôn, vì là định nghĩa: mỗi mạch được đếm một lần |
| $M_\mathrm{w} = \sum N_iM_i^2/\sum N_iM_i$ | @eq:avg-mw | luôn luôn, vì là định nghĩa: mỗi gam được đếm một lần |
| $\text{Đ} = M_\mathrm{w}/M_\mathrm{n}$ | @eq:avg-dispersity | luôn luôn; nó chỉ bằng 1 khi mọi mạch giống hệt nhau |
| $\Pi = \rho RT/M_\mathrm{n}$ | @eq:avg-osmosis | dung dịch vô cùng loãng |
| $[\eta] = KM^a$ | @eq:gnt-power | một polymer trong một dung môi ở một nhiệt độ, mạch không quá ngắn |

### Mạch lớn lên từng bước

| Công thức | Số | Nó đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:stg-carothers | mỗi phân tử có hai đầu, hai loại đầu nhiều bằng nhau, không có vòng |
| $X_\mathrm{n} = (1+s)/(1+s-2sp)$ | @eq:stg-balance | $p$ đếm loại đầu ít hơn |
| $X_\mathrm{n} = 1 + \sqrt K$ | @eq:stg-closed-length | bình kín, lúc đầu không có nước |
| $w_x = x\,p^{x-1}(1-p)^2$ | @eq:flr-mass | một khả năng $p$ cho mọi đầu, không có vòng |
| $\text{Đ} = 1 + p$ | @eq:flr-dispersity | như trên |
| $p_\mathrm{c} = 1/(f-1)$ | @eq:gel-critical | đơn vị có $f$ cánh tay như nhau, không có vòng |

### Mạch lớn lên ở một đầu

| Công thức | Số | Nó đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $r = k_\mathrm{p}[\mathrm{M}]\sqrt{ek_\mathrm{d}[\mathrm{I}]/k_\mathrm{t}}$ | @eq:rdc-rate | trạng thái dừng, mạch chỉ kết thúc từng đôi |
| $X_\mathrm{n} = 2\nu/(1+\lambda)$ | @eq:rdc-pairs | mạch dài, không có sự chuyển mạch |
| $1/X_\mathrm{n} = 1/X_{\mathrm{n},0} + C\,[\mathrm{T}]/[\mathrm{M}]$ | @eq:rdc-mayo | độ chuyển hoá nhỏ, và gốc tự do mới sớm bắt đầu lại |
| $T_\mathrm{c} = \Delta H/(\Delta S + R\ln([\mathrm{M}]/c_\mathrm{pure}))$ | @eq:cei-ceiling | mạch dài có đầu đang sống, và nồng độ được nêu rõ |
| $F_1 = (r_1f_1^2 + f_1f_2)/(r_1f_1^2 + 2f_1f_2 + r_2f_2^2)$ | @eq:cop-mayo-lewis | độ chuyển hoá nhỏ, chỉ đơn vị cuối có ảnh hưởng, không có đường lui |
| $X_\mathrm{n} = ([\mathrm{M}]_0 - [\mathrm{M}])/[\mathrm{I}]_0$ | @eq:ctl-ratio | mỗi chất khơi mào bắt đầu một mạch, và không mạch nào chết |
| $\text{Đ} = 1 + 1/X_\mathrm{n}$ | @eq:ctl-width | như trên, và mọi mạch bắt đầu cùng lúc |
| $mm = 1 - 3\sigma(1-\sigma)$ | @eq:tac-site | tâm chọn phía, và mỗi lần chọn là tự do |
| $mm = P^2$ | @eq:tac-end | đơn vị cuối chọn, và mỗi lần chọn là tự do |

### Chất dẻo đã thành món đồ

| Công thức | Số | Nó đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $w_\mathrm{c} = \rho_\mathrm{c}(\rho-\rho_\mathrm{a})/[\rho(\rho_\mathrm{c}-\rho_\mathrm{a})]$ | @eq:hrd-share | chỉ có tinh thể và đám rối, không có không khí, không có chất độn |
| $T_\mathrm{g} = T_\infty - K/M_\mathrm{n}$ | @eq:hrd-length | một mô hình cho một polymer, mạch không quá ngắn |
| $M_\mathrm{n}' = M_\mathrm{n}/(1+q)$ | @eq:lif-cuts | $q$ nhát cắt cho mỗi mạch, không có tấm lưới và không mất khối lượng; đúng cho mọi đám đông |

## Chất dẻo trên một bao bì {#sec:m1-table-codes}

| Mã | Chất dẻo | Mắt xích, g/mol | Khối lượng riêng, g/cm³ |
| ------ | -------------------------------- | -------------------- | ------------------------------ |
| 1 | PET | 192,17 | 1,38 [@wikipediapolyester2026] |
| 2 | polyethylene (polietilen) cứng, HDPE | 28,05 | 0,96 [@phengsaart2022] |
| 3 | PVC | 62,50 | 1,4 [@wikipediapvc2026] |
| 4 | polyethylene mềm, LDPE | 28,05 | 0,92 [@phengsaart2022] |
| 5 | polypropylene (polipropilen), PP | 42,08 | 0,90 [@phengsaart2022] |
| 6 | polystyrene (polistiren), PS | 104,15 | 0,96 đến 1,05 [@wikipediapolystyrene2026] |
| 7 | mọi loại khác | | |

Các khối lượng được tính từ công thức. Bốn trong số các loại khác: nylon 6,6 có 226,32 g/mol, nylon 6 có 113,16, một đơn vị lactic acid (axit lactic) của PLA có 72,06, và thuỷ tinh hữu cơ có 100,12. Một cái mã gọi tên mắt xích. Nó không hứa rằng sẽ có người tái chế món đồ (@sec:lif-code).

## Các bước đã đi xa đến đâu {#sec:m1-table-steps}

Tính bằng @eq:stg-carothers và @eq:flr-mass-average. Các khối lượng bỏ qua hai đầu mạch.

| Độ chuyển hoá $p$ | $X_\mathrm{n}$ | $X_\mathrm{w}$ | $M_\mathrm{n}$ của nylon 6,6, g/mol | $M_\mathrm{n}$ của PET, g/mol |
| ---------------- | -------- | -------- | -------------------- | -------------------- |
| 0,90 | 10 | 19 | 1132 | 961 |
| 0,95 | 20 | 39 | 2263 | 1922 |
| 0,98 | 50 | 99 | 5658 | 4804 |
| 0,99 | 100 | 199 | 11 316 | 9608 |
| 0,995 | 200 | 399 | 22 632 | 19 217 |

## Một lọ polyethylene {#sec:m1-table-srm}

SRM 1475 là mẫu mà các Chương 2, 3, 5, 13 và 14 muốn nói đến khi chúng viết "một mẫu polyethylene thật". Các con số lấy từ giấy chứng nhận của nó [@nbs1475].

| Trung bình | g/mol | Từ |
| ------------------------------ | ---------------------- | ---------------------- |
| $M_\mathrm{w}$ | 52 000 ± 2000 | ánh sáng tán xạ |
| $M_\mathrm{n}$ | 18 310 ± 360 | cái cột của @sec:avg-large-ones-first |
| $M_\mathrm{w}$ | 53 070 ± 620 | cùng cái cột ấy |
| $M_z$ | 138 000 ± 3700 | cùng cái cột ấy |

Con số đứng sau dấu ± là độ lệch chuẩn của giá trị trung bình.

## Gốc tự do ở 60 °C {#sec:m1-table-radicals}

Từ một bài báo [@alghamdi2024]. Dung dịch có 0,67 mol/L monomer. Hai hằng số tính bằng L/(mol s). Độ dài thì bài báo tính ra, không đo.

| Monomer | $k_\mathrm{p}$ | $k_\mathrm{t}$ | Độ dài trung bình |
| ------------------------------ | ---------- | ---------------------- | ------------ |
| styrene (stiren) | 341 | $3{,}95 \times 10^{8}$ | 18 |
| methyl methacrylate (metyl metacrylat) | 834 | $9{,}64 \times 10^{7}$ | 59 |
| dodecyl methacrylate (đođecyl metacrylat) | 1281 | $1{,}98 \times 10^{7}$ | 199 |

Với styrene là chất lỏng nguyên chất, 8,7 mol/L, sự lớn lên có $\Delta H = -70$ kJ/mol và $\Delta S = -104$ J/(mol K). Chỉ so sánh với một giá trị của bảng khác khi bạn biết nồng độ của nó (@sec:cei-more-room).

## Bảy cái trần {#sec:m1-table-ceilings}

Cho các monomer nguyên chất, từ một bách khoa thư dựa theo một cuốn giáo trình [@wikipediaceiling2026].

| Monomer | Trần, °C | Monomer | Trần, °C |
| ------------------------------ | ------------ | ------------------------------ | ------------ |
| α-methylstyrene (α-metylstiren) | 66 | isoprene (isopren) | 466 |
| isobutene (isobutilen) | 175 | butadiene (butađien) | 585 |
| methyl methacrylate | 198 | ethene (etilen) | 610 |
| styrene | 395 | | |

Nhiều mạch vỡ ra theo những cách khác từ lâu trước khi đến trần của chúng (@sec:cei-what-comes-back).

## Bốn cặp monomer {#sec:m1-table-ratios}

| Monomer 1 | Monomer 2 | $r_1$ | $r_2$ | Nguồn |
| ---------------------------- | ---------------------------- | ---------- | ---------- | ------------------------ |
| styrene | methyl methacrylate | 0,44 | 0,44 | 80 °C [@wakiuchi2026] |
| pentafluorostyrene | methyl methacrylate | 3,50 | 0,20 | [@peltekoff2020] |
| methyl methacrylate | dibutyl itaconate (đibutyl itaconat) | 3,53 | 0,38 | 70 °C [@gupta2025] |
| maleic anhydride (anhiđrit maleic) | styrene | 0,01 | 0,02 | [@wikipediamayolewis2026] |

Cặp thứ hai không đi khớp qua các điểm trong chính bài báo của nó, và Chương 9 hỏi vì sao (@sec:cop-are-they-different). Hai nhiệt độ của mười chất dẻo nằm ở @sec:m1-map-of-the-plastics.

## Ba mươi chín ý sai {#sec:m1-table-wrong}

Mỗi dòng nói một điều nghe có vẻ đúng. Nếu bạn gật đầu với dòng nào, hãy đọc cái khung của nó.

| Nghe có vẻ đúng | Điều gì chống lại nó |
| ---------------------------------------------- | -------------------- |
| Nhựa là một chất | @mis:btl-one-plastic |
| Hình tam giác là một lời hứa | @mis:btl-triangle-promise |
| Polymer là một đống phân tử nhỏ | @mis:btl-pile |
| Người ta thấy các mạch trước rồi mới đo | @mis:gnt-seen-first |
| Polymer là một đống monomer | @mis:gnt-pile |
| Phân tử lớn có hiệu ứng lớn | @mis:gnt-large-effect |
| Mọi mạch trong một mẫu dài bằng nhau | @mis:avg-all-the-same |
| Trung bình là độ dài thường gặp nhất | @mis:avg-average-is-common |
| Mẫu lớn hơn thì khối lượng mol lớn hơn | @mis:avg-larger-sample |
| Một mạch ăn hết monomer này đến monomer khác | @mis:stg-one-after-another |
| 95 phần trăm là gần xong | @mis:stg-95-is-good |
| Nước chỉ là sản phẩm phụ | @mis:stg-water-is-a-side-matter |
| Phần lớn các mạch dài gần bằng trung bình | @mis:flr-most-are-average |
| Đã là ngẫu nhiên thì không nói trước được gì | @mis:flr-chance-means-anything |
| Tấm lưới đến khi mọi đầu đã phản ứng | @mis:gel-all-ends-first |
| Gel là một chất lỏng đặc | @mis:gel-thick-liquid |
| Mọi mạch cùng nhau lớn lên chậm rãi | @mis:rdc-all-together |
| Nhiều chất khơi mào hơn, mạch dài hơn | @mis:rdc-more-starter |
| Chất khơi mào là chất xúc tác | @mis:rdc-starter-as-catalyst |
| Nhiệt phá các liên kết mạnh, và chỉ có thế | @mis:cei-heat-breaks-the-strongest |
| Trên trần thì chất dẻo rã ra ngay | @mis:cei-above-means-falls-apart |
| Sự lớn lên tạo ra trật tự, nên đáng lẽ nó không được xảy ra | @mis:cei-order-is-forbidden |
| Cho vào thế nào thì ra thế ấy | @mis:cop-mixture-is-chain |
| Copolymer là hỗn hợp của hai chất dẻo | @mis:cop-copolymer-is-blend |
| Sống nghĩa là sôi nổi | @mis:ctl-living-is-alive |
| Sự lớn lên có điều khiển không có mạch chết | @mis:ctl-no-dead-chains |
| Điều khiển tốt hơn thì nhanh hơn | @mis:ctl-control-is-faster |
| Xoay cho đến khi khớp | @mis:tac-turn-it-straight |
| Atactic nghĩa là không tinh khiết | @mis:tac-atactic-is-impure |
| Kim loại đi dọc theo mạch | @mis:tac-pulls-along |
| Vòng sáu không có sức căng và không bao giờ mở | @mis:rop-six-never-opens |
| Các vòng treo trong mạch như những hạt cườm | @mis:rop-ring-in-the-chain |
| Compostable nghĩa là ở đâu nó cũng tan biến | @mis:rop-compostable |
| Chất dẻo nóng chảy ở một nhiệt độ, như nước đá | @mis:hrd-one-melting-point |
| Chất dẻo cứng có liên kết mạnh hơn | @mis:hrd-strong-bonds |
| Thuỷ tinh là thứ làm cửa kính | @mis:hrd-only-window-glass |
| Cái gì đã vụn ra thì mất rồi | @mis:lif-powder-is-gone |
| Tái chế nghĩa là tốt như mới | @mis:lif-recycled-is-new |
| Hình tam giác nói rằng nó sẽ được tái chế | @mis:lif-triangle |
