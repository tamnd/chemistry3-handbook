---
title: Tóm tắt
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/summary.md
source_hash: 5cea5e8c
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:rys-summary có hai kiểu kết thúc, ba cuộc gặp và ba lối ra. Hãy che các chữ đi và tự nói lại. Rồi xem bạn đã bỏ sót gì: rất có thể đó là chữ *phần*.

::: figure fig:rys-summary {fig=p10-05-summary-range-and-half width=1}
Cả chương trên một trang. Phía trên là một bức tường và một trò xổ số. Ở giữa là ba kết cục của một photon. Phía dưới là ba cách để nhận ít hơn.
:::

- *Các cặp ion.* Một hạt mang điện giật các electron ra lúc đi ngang. Trong không khí, mỗi cặp giá 34 eV, khoảng gấp đôi giá của chính electron ấy (@sec:rys-thirty-four).
- *Nặng và ngắn.* Một hạt alpha đi thẳng, tạo ra nhiều ion nhất ở gần cuối đường, và dừng lại sau một quãng chạy (@def:rys-range). Với những vật liệu khác nhau, đó gần như là cùng một khối lượng trên mỗi xentimét vuông.
- *Bên ngoài và bên trong.* Cái làm cho một tia dễ bị chặn ở bên ngoài lại làm nó mạnh ở bên trong (@sec:rys-outside-inside).
- *Nhẹ và ngoằn ngoèo.* Một electron đi ngoằn ngoèo. Đường đi của nó dài hơn độ sâu nó tới, và gần các hạt nhân nặng nó tạo ra photon. Vì vậy lớp đầu tiên là một lớp nhẹ (@sec:rys-braking).
- *Trò xổ số.* Mỗi lớp dày bằng nhau lấy cùng một phần của một chùm photon. Có một lớp giảm nửa, và không có điểm kết thúc (@law:rys-attenuation, @def:rys-half-value-layer).
- *Ba kết cục.* Một electron lấy tất cả, một electron lấy một phần, hoặc một cặp được tạo ra (@sec:rys-who-rules). Kết cục thứ nhất tạo ra đỉnh trong một phổ, và kết cục thứ hai tạo ra sườn cùng cái mép của nó.
- *Ba cách để nhận ít hơn.* Khoảng cách, thời gian và một lớp chắn nhân với nhau (@sec:rys-three-ways). Và bức tường thì không nhớ gì.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------------------ | ------------ | ------------------------------ |
| số cặp $= E/34\ \mathrm{eV}$ | @ex:rys-ion-pairs | hạt dừng lại trong không khí |
| $E_\text{nhiều nhất} = 4mE/M_\alpha$ | @eq:rys-most | một hạt nặng, chậm và một electron đứng yên |
| $I = I_0\,e^{-(\mu/\rho)\rho x}$ | @eq:rys-attenuation | photon, một năng lượng, một chùm hẹp |
| $d_{1/2} = \ln 2/\mu$ | @eq:rys-half-layer | như trên |
| $E_\text{mép} = E\,\dfrac{2E/mc^2}{1+2E/mc^2}$ | @eq:rys-compton-edge | một cú va, một electron gần như tự do |
| $I_2/I_1 = (r_1/r_2)^2$ | @eq:rys-square | một nguồn nhỏ, ở giữa không có gì |

## Chỗ hay sai, và cách tránh

| Chỗ sai | Cách tránh |
| ------------------------------ | ------------------------------------------ |
| "Cái gì chặn được kẻ mạnh thì chặn được kẻ yếu." | Trước hết hãy hỏi tia ấy có điện tích không (@mis:rys-strong-one). |
| "Bức tường đủ dày rồi, nên không có gì đi qua." | Có một phần đi qua. Hãy hỏi phần ấy lớn bao nhiêu (@mis:rys-thick-enough). |
| "Chì là tốt nhất cho mọi tia." | Với tia beta, một lớp nhẹ phải đứng trước (@sec:rys-braking). |
| "Bây giờ tấm tạp dề chứa đầy tia." | Các tia đã kết thúc, và nó ấm hơn một chút (@mis:rys-wall-remembers). |
| "Sau bốn lớp giảm nửa còn một phần mười sáu." | Trong một chùm rộng thì nhiều hơn hẳn (@sec:rys-narrow-and-broad). |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E$ | năng lượng của một hạt hay một photon, eV, keV hoặc MeV | @eq:rys-speed |
| $\mu$ | hệ số suy giảm, 1/cm | @eq:rys-attenuation |
| $\mu/\rho$ | cũng hệ số ấy cho mỗi gam trên một xentimét vuông, cm²/g | @eq:rys-attenuation |
| $\rho$ | khối lượng riêng, g/cm³ | @eq:rys-attenuation |
| $x$ | bề dày của một lớp, cm | @eq:rys-attenuation |
| $d_{1/2}$ | bề dày giảm một nửa, cm hoặc mm | @eq:rys-half-layer |
| $I$, $I_0$ | số photon mỗi giây, sau và trước một lớp chắn | @eq:rys-attenuation |
| $m$, $mc^2$ | khối lượng của electron; năng lượng nghỉ của nó, 511 keV | @eq:rys-rest |

## Năm câu hỏi cho ngày mai

1. Vì sao tia có nhiều năng lượng hơn lại dừng trước?
2. Định luật nào của Chương 3 quay lại với xentimét, và vì sao?
3. Vì sao không ai đặt chì lên trước để chắn tia beta?
4. Khoảng trống giữa 477 và 662 keV nói với bạn điều gì?
5. Ba cách để nhận ít hơn là gì, và vì sao chúng nhân với nhau?
