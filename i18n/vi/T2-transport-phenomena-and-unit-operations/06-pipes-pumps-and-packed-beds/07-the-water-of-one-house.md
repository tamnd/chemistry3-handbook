---
title: Nước của một ngôi nhà
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/07-the-water-of-one-house.md
source_hash: 0f5cc0b2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Ví dụ dưới đây do tính ra. Nếu bạn làm bài thực hành này, hãy cho chúng tôi biết con số nào trong đó làm bạn ngạc nhiên.

Nâng nước cho nhà bạn tốn bao nhiêu? Đây là bài thực hành bằng giấy và bút chì. Không ai mở ống, bơm hay hộp đồng hồ nước. Mọi thứ bạn cần đều có trên hoá đơn tiền nước, hoặc đếm được ở cầu thang.

::: lab lab:pum-one-house (Nâng nước cho nhà tôi tốn bao nhiêu?) {kind=data data=T2/pipe-friction}

**Đoán trước.** Hãy ghi một điều bạn đoán: trong toàn bộ năng lượng mà nước nhà bạn cần trong một năm, phần nào để nâng nước lên, và phần nào để đun nóng?

**Thu thập.** Điền cột bên phải của tờ giấy (@fig:pum-data-lab-one-house).

1. Đếm số tầng từ mặt đường đến vòi nước của bạn. Mỗi tầng lấy 3 m. Đó là độ cao $z$.
2. Đọc trên hoá đơn tiền nước xem nhà bạn dùng bao nhiêu mét khối trong một năm. Nếu không có hoá đơn, hãy lấy 40 m³ cho mỗi người.
3. Ước lượng lưu lượng của vòi nước hay vòi sen. Phần lớn cho từ 0,1 đến 0,3 L/s.

**Tính.**

1. Công để nâng 1 m³ lên $z$ là $\rho gz$. Hãy cho kết quả bằng kilôjun và bằng kilôoát giờ (1 kWh = 3600 kJ).
2. Trước vòi, nước nên còn khoảng 20 m cột áp. Hãy cộng thêm phần này.
3. Tính cột áp của ma sát cho một ống nhẵn dài bằng chiều cao ngôi nhà. Làm hai lần, cho 15 mm và cho 20 mm. Dùng bốn bước của @ex:pum-four-steps.
4. Cộng ba cột áp lại. Lấy một cái bơm biến một nửa điện năng của nó thành áp suất. Cho 1 m³ thì cần bao nhiêu kilôoát giờ, và cho cả năm thì bao nhiêu?
5. Với mỗi bề ngang ấy, ma sát chiếm phần nào của cột áp?
6. Bây giờ tính nhiệt cho 1 m³ nước đun từ 10 lên 45 °C. Một kilôgam cần 4,19 kJ cho mỗi kelvin. Lượng này gấp mấy lần việc nâng nước?

:::

::: figure fig:pum-data-lab-one-house {fig=t2-06-data-lab-one-house width=1}
Tờ giấy cho bài thực hành. Cột giữa đã điền cho một căn hộ ở tầng sáu, làm ví dụ, do tính ra. Cột bên phải là của bạn.
:::

## Bạn sẽ thấy gì {#sec:pum-house-find}

Hãy che phần này lại cho đến khi bạn điền đầy tờ giấy.

Với một căn hộ ở tầng sáu, dùng 100 m³ trong một năm và lưu lượng 0,20 L/s, chúng tôi được như sau. Nâng nước cần 18 m, vòi cần 20 m, còn ma sát cần 2,1 m trong ống 15 mm và 0,5 m trong ống 20 mm. Tổng là khoảng 40 m. Đó là 390 kJ hay 0,11 kWh cho một mét khối, và tính cả bơm là 0,22 kWh. Trong một năm là 22 kWh.

Đun một mét khối nước ấm thêm 35 K cần 147 000 kJ, hay 41 kWh. Con số này gấp *hai trăm lần* việc nâng nước. Vậy ai muốn tiết kiệm năng lượng về nước thì nên để ý vòi nước nóng chứ không phải cái bơm. Bạn đoán có gần đúng không?

Ở đây ma sát chỉ chiếm một phần nhỏ, vì đường đi trong một ngôi nhà rất ngắn. Trong cái ống dài của @ex:pum-four-pipes, ma sát là tất cả.

## Không thành công? {#sec:pum-house-trouble}

- *Ma sát lớn hơn độ cao.* Hãy xem lưu lượng. Có phải bạn đặt lít vào chỗ công thức cần mét khối không? 0,20 L/s là 0,00020 m³/s.
- *Ma sát nhỏ đi một nghìn lần.* Hãy xem bề ngang. Trong công thức, nó tính bằng mét.
- *Nước nhà bạn chảy xuống từ bể trên mái.* Vậy thì có người đã nâng nó lên bể. Hãy lấy độ cao của bể làm $z$.

## Thay đổi một điều {#sec:pum-house-change}

Ngôi nhà cao lên gấp đôi, tầng nào cũng có bấy nhiêu người như trước. Trong các con số của bạn, số nào giữ nguyên, số nào tăng gấp đôi, và số nào còn tăng nhiều hơn? Hãy nghĩ đến cái ống duy nhất ở chân nhà phải mang nước cho mọi tầng.
