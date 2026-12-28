---
title: Tóm tắt
source: content/A3-instrumental-analysis/04-build-a-spectrometer/summary.md
source_hash: dd2ff8ec
translator: agent:vi-2026-12
reviewed_by: ""
---

Tiền đã mua được gì? Những cái khe hẹp mà phía sau vẫn đủ ánh sáng, bóng tối, và một thang đo có người kiểm tra. Quy tắc phân loại ánh sáng thì trong cái hộp và trong cái máy đều như nhau. @fig:grt-summary có bốn bộ phận quyết định.

::: figure fig:grt-summary {fig=a3-04-summary-what-money-buys width=1}
Bốn bộ phận của một máy đo phổ, mỗi bộ phận quyết định điều gì, và nó làm gì trong cái hộp của chương này.
:::

- *Cách tử* đưa mỗi bước sóng đi theo những hướng riêng, nơi các sóng từ mọi khe đúng nhịp với nhau (@law:grt-orders).
- *Bậc lớn nhất* là số nguyên lớn nhất nằm trong $d/\lambda$. Từ bậc hai trở đi, với tấm phim 500 khe trong một milimét, các cái quạt màu chồng lên nhau (@ex:grt-four-orders).
- *Nhiều khe làm vạch hẹp lại.* Hiệu nhỏ nhất là $\lambda/(mN)$ với $N$ khe được chiếu sáng (@law:grt-slits-in-light).
- *Một vị trí trên cây thước thành một bước sóng* nhờ ba độ dài. Độ dài nào cũng có sai số, và sai số lớn nhất quyết định (@ex:grt-own-error).
- *Một vạch đã biết* loại sai số của tấm phim và của chiều dài ra khỏi thang đo (@sec:grt-known-line).
- *Một vạch là ảnh của cái khe.* Bề rộng của nó tính bằng nanômét là bề rộng dải phổ (@def:grt-bandwidth).
- *Một phần mười:* bề rộng dải phổ không nên quá một phần mười bề rộng dải của chất (@sec:grt-band-through-slit).
- *Khe hẹp thì tốn ánh sáng*, và trong một cái máy có hai khe thì tốn hai lần (@sec:grt-price).
- *Ánh sáng lạc dựng một cái trần* cho độ hấp thụ ở $-\log_{10} s$, và làm cho mọi thứ dưới trần bị đọc quá thấp (@eq:grt-stray).
- *Ánh sáng có bước sóng bằng một nửa* đến cùng một chỗ ở bậc hai. Một tấm lọc chặn được nó (@ex:grt-second-order).
- *Bộ đơn sắc* cho một dải hẹp đi ra, và cách tử quay để chọn dải ấy (@def:grt-monochromator). Một dãy đầu dò đọc mọi màu cùng một lúc.
- *Bước giữa hai điểm không phải là sai số của thang đo.* Một cái máy mở có bước 0,02 nm mà vẫn sai 0,1 nm (@ex:grt-hanoi).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $d\sin\theta = m\lambda$ | @eq:grt-orders | ánh sáng rọi vuông góc vào cách tử |
| $\Delta\lambda = \lambda/(mN)$ | @eq:grt-smallest | các khe của cách tử quyết định, chứ không phải khe hở ở lối vào |
| $\lambda = d\,x/\sqrt{x^2+L^2}$ | @eq:grt-scale | bậc một, và điểm 0 của thang đo ở ngay cái khe |
| $A_\text{đọc} = -\log_{10}\left((1-s)10^{-A}+s\right)$ | @eq:grt-stray | luôn có cùng một tỉ phần $s$ đến nơi |

## Điều gì hay hỏng, và làm gì thì được

| Bạn thấy | Lí do | Điều giúp được |
| --- | --- | --- |
| mọi bước sóng đều quá cao hoặc quá thấp theo gần như cùng một tỉ lệ | khoảng cách khe của tấm phim hoặc chiều dài hộp | một vạch đã biết |
| một vạch rộng bằng ngón tay | cái khe | khép khe lại, hoặc dựng một cái hộp dài hơn |
| đỉnh của một dải hẹp bị quá thấp | bề rộng dải phổ quá lớn | một cái khe bằng một phần mười bề rộng dải |
| các con số run | quá ít ánh sáng | mở khe ra, nếu dải của chất cho phép |
| một cái đỉnh phẳng, luôn ở cùng một độ hấp thụ | ánh sáng lạc | giấy đen, băng dính, một mẫu loãng hơn |
| một dải ở chỗ mà chất không có dải nào | một vị khách từ bậc hai | một tấm lọc |
| một hình vẽ mịn của một vạch rộng | nhiều điểm, khe rộng | không gì cả; hãy nhìn bề rộng dải phổ |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $d$ | khoảng cách khe của cách tử, tính bằng nm | @def:grt-grating |
| $\theta$ | góc so với hướng đi thẳng | @eq:grt-orders |
| $m$ | bậc, một số nguyên | @eq:grt-orders |
| $N$ | số khe được chiếu sáng | @eq:grt-smallest |
| $L$ | chiều dài từ thang đo đến tấm phim, tính bằng mm | @eq:grt-scale |
| $x$ | vị trí trên thang đo, tính bằng mm | @eq:grt-scale |
| $s$ | tỉ phần ánh sáng lạc, không có đơn vị | @eq:grt-stray |

## Sáu câu hỏi cho ngày mai

Gập sách lại và một ngày sau hãy trả lời. Mục ghi trong ngoặc có câu trả lời.

1. Vì sao ngọn đèn ở giữa vẫn trắng? (@sec:grt-two-slits)
2. Ánh sáng 700 nm có bao nhiêu bậc sau một tấm phim 1000 khe trong một milimét? (@sec:grt-how-many-orders)
3. Trong ba sai số của cái hộp, sai số nào lớn nhất? (@sec:grt-own-error)
4. Một vạch trong phổ trông thế nào nếu cái khe là một lỗ tròn? (@sec:grt-wrong-ideas)
5. Một máy không bao giờ cho thấy quá 1,7. Ánh sáng lạc của nó là bao nhiêu? (@sec:grt-find-stray)
6. Một bức ảnh có 0,2 nm cho mỗi điểm ảnh. Bạn biết gì về bề rộng dải phổ? (@sec:grt-more-pixels)
