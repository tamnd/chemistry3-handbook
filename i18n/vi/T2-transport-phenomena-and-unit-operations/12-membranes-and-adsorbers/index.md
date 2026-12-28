---
title: Màng và tầng hấp phụ
source: content/T2-transport-phenomena-and-unit-operations/12-membranes-and-adsorbers/index.md
source_hash: 14a7637a
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mbr-opening-two-bars {fig=t2-12-opening-two-bars width=1}
Hai cái giá cho cùng một mét khối nước ngọt lấy từ biển. Thanh trên là nhiệt để đun cho nước bay hơi hết. Công tối thiểu nhỏ đến mức ở thang này phải nhờ đến kính lúp. Trong kính lúp, phóng to bốn mươi lần, là công tối thiểu và, ở thanh nhạt màu, phần mà một nhà máy thật cần đến.
:::

Trên một bờ biển nóng, một cái bơm chạy rì rì sau bức tường. Nước biển vào ở đầu này của gian máy, nước ngọt ra ở đầu kia. Cứ mỗi mét khối, tức một nghìn lít, nhà máy dùng khoảng 3 kWh điện [@gude2020]. Với ngần ấy năng lượng, một ấm điện đun sôi được nước cho ba mươi lít trà.

Nếu bạn *đun* cả mét khối ấy cho bay hơi hết rồi hứng lấy hơi, bạn cần 627 kWh nhiệt. Vậy là với phần năng lượng của một cái ấm, cái bơm làm được việc của hai trăm cái. Mẹo nằm ở đâu?

| Một mét khối nước ngọt từ biển | Năng lượng, kWh |
| --- | ---: |
| đun bay hơi hết và hứng hơi một lần | 627 |
| một nhà máy thật dùng màng | khoảng 3 |
| mức ít nhất mà tự nhiên cho phép | 0,72 |

Trong nhà máy ấy không có gì sôi cả. Nước bị ép qua một lớp da mỏng nằm trên một lớp dày có nhiều lỗ xốp, và phần lớn muối ở lại phía sau (@fig:mbr-three-views-membrane). Lớp da ấy là một cái màng. Dòng cuối của bảng là cái giá mà không ai xuống thấp hơn được. Trong chương này, bạn sẽ tính ra nó. Sau đó bạn sẽ tìm hiểu vì sao giá thật cao gấp bốn lần.

::: figure fig:mbr-three-views-membrane {fig=t2-12-three-views-membrane width=1}
Một cái màng dưới ba góc nhìn. Bên trái là điều bạn thấy, một cuộn các tấm nằm trong ống. Ở giữa là việc các hạt làm bên trong lớp da. Bên phải là lượng nước đi qua ở mỗi áp suất.
:::

Nửa sau của chương nói về các chất khí. Ở đó không có lớp da nào, mà có một tầng hạt chứa đầy những căn phòng tí hon. Một khí ở lại trong phòng, khí kia đi tiếp. Bạn sẽ gặp lại đúng hai câu hỏi ấy. Tách ra thì tốn ít nhất là bao nhiêu? Và điều gì làm cho cỗ máy thật chậm hơn, đắt hơn?

::: figure fig:mbr-look-here-first {fig=t2-12-look-here-first width=1}
Hãy nhìn vào đây trước. Hai thứ nước, một bức vách, một sức đẩy. Không đẩy thì nước đi về phía muối. Đẩy thật mạnh thì nước đi ngược lại.
:::

Đừng nghĩ đến một cái rây. Với cái rây, đẩy bao nhiêu cũng có một ít nước chảy. Còn ở đây, 26 bar đầu tiên không cho bạn giọt nào (@fig:mbr-look-here-first).

## Mục tiêu

Học xong chương này, bạn có thể:

- tính công tối thiểu của một phép tách, và nói một cỗ máy còn cách mức ấy bao xa;
- đoán trước một cái màng cho bao nhiêu nước đi qua, và bao nhiêu muối đi theo;
- nói vì sao muối dồn lại ở mặt màng, và cái gì đưa nó đi;
- tính một tầng hạt giữ được bao nhiêu khí, và làm sao lấy khí ấy ra;
- theo dõi một ranh giới đi qua tầng hạt, và nói khi nào phải đổi sang tầng mới;
- chọn một cách tách, và bảo vệ lựa chọn ấy bằng bốn câu hỏi.

## Bạn đã sẵn sàng chưa?

1. Một dung dịch có áp suất thẩm thấu 5 bar. Bên kia vách là nước tinh khiết. Bạn ép lên dung dịch 3 bar. Nước đi về phía nào?
2. Bạn trộn nửa mol khí lí tưởng này với nửa mol khí lí tưởng khác ở 25 °C. Năng lượng Gibbs tăng hay giảm, và khoảng bao nhiêu?
3. Một màng nước đứng yên dày 50 µm. Với muối, $D$ là $1{,}5\times10^{-9}$ m²/s. Hệ số $k$ lớn bao nhiêu?

Đây là câu trả lời. Ở câu 1, nước đi vào dung dịch, vì 3 nhỏ hơn 5. Ở câu 2, năng lượng giảm $RT\ln 2$ = 1,7 kJ. Ở câu 3, $k = D/\delta$ = 3,0 × 10⁻⁵ m/s. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Áp suất thẩm thấu.** Nước đi qua vách về phía có nhiều chất tan hơn. Phần áp suất thêm vào để chặn nó lại là áp suất thẩm thấu $\Pi$ (@def:osm-osmotic-pressure). Với dung dịch loãng, $\Pi = cRT$, trong đó $c$ đếm mọi hạt không qua được vách (@eq:osm-van-t-hoff).

> **Trộn lẫn thì sinh công.** Khi tạo ra một mol hỗn hợp lí tưởng, năng lượng Gibbs giảm một lượng bằng $RT$ nhân với tổng các $x\ln(1/x)$ (@sec:mix-g-of-mixing). Phần được lợi ấy đến từ entropy.

## Chương này đứng ở đâu

Các phép tách ở Chương 9 đến 11 dùng nhiệt, dùng một chất lỏng thứ hai, hoặc dùng bộ lọc cho các hạt. Chương này có thêm hai cách: một lớp da mỏng cho một thứ đi qua, và một tầng hạt giữ một thứ lại. Nó lấy màng đứng yên từ Chương 4 và hệ số $k$ từ Chương 5. Dòng chảy qua tầng hạt thì đã có một chương riêng (Chương 6). Còn chuyện xảy ra trong lớp vỏ của một tế bào sống nằm ở Tập B1.

## Dự đoán

Một bên màng là nước biển, bên kia là nước ngọt. Bạn ép lên nước biển 10 bar. Đó là áp suất ở dưới sâu 100 m nước. Điều gì xảy ra?

- Một ít nước ngọt đi ra khỏi nước biển.
- Không có gì chuyển động.
- Nước ngọt đi *vào* nước biển.

Hãy ghi một câu trả lời và một lí do. Lời giải ở @sec:mbr-three-ways.
