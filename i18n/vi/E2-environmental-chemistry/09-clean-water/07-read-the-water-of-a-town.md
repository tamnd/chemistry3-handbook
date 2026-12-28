---
title: Đọc nước của một thành phố
source: content/E2-environmental-chemistry/09-clean-water/07-read-the-water-of-a-town.md
source_hash: b122a9ae
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số là thật. Các bước và các câu trả lời do chúng tôi tính ra, và chưa ai làm trang này cùng một lớp học.

## Câu hỏi {#sec:tap-report-lab}

Nước của thành phố này có sạch không? Nghe như một câu hỏi chỉ cần trả lời bằng một chữ. Một bản báo cáo có 25 hàng, và mỗi hàng trả lời một phần nhỏ của câu hỏi ấy.

::: figure fig:tap-report {fig=e2-09-report-of-a-works width=1}
Cách đọc một hàng của báo cáo. Thành phố và mọi con số đều tự nghĩ ra. Một hàng có sáu thứ: chất gì, theo đơn vị nào, đo bao nhiêu lần, trung vị, giá trị cao nhất, và giới hạn.
:::

Hãy viết ba dự đoán trước khi bắt đầu. Chất đến gần giới hạn của mình nhất là (nitrate, sắt, trihalomethane, arsenic). Nitrate cao nhất vào (mùa đông và mùa xuân, mùa hè, mùa thu). Số hàng có giá trị cao nhất bằng 0 là ______.

::: lab lab:tap-report (Một năm nước máy) {kind=data data=tap-rennes-2025}

**Số liệu.** Cơ quan y tế của vùng đã lấy 285 mẫu nước của Rennes trong năm 2025. Dịch vụ Hub'Eau công bố tất cả các mẫu. Chúng tôi lập bảng số từ danh sách ấy, và chương trình làm việc đó nằm bên cạnh số liệu.

| Bộ số liệu | Có gì bên trong | Từ đâu đến | Giấy phép |
| --- | --- | --- | --- |
| `tap-rennes-2025` | `numbers.csv`: 25 hàng với số lần đo, giá trị thấp nhất, trung vị và giá trị cao nhất, và giới hạn; `samples.csv`: 285 mẫu; `trihalomethanes.csv`: 15 mẫu | [@hubeau2026] | Licence Ouverte, Etalab |

Đây là một phần của `numbers.csv`. Một *giới hạn* bảo vệ sức khoẻ. Một *giá trị tham chiếu* nói rằng nhà máy đang chạy đúng như phải chạy.

| chất gì | đơn vị | số lần đo | trung vị | cao nhất | giới hạn hoặc tham chiếu |
| --- | --- | --: | --: | --: | --- |
| *E. coli* | trong 100 mL | 283 | 0 | 0 | giới hạn 0 |
| pH | | 566 | 8,0 | 8,3 | tham chiếu 6,5 đến 9 |
| độ đục ở vòi | NFU | 281 | 0 | 1,6 | tham chiếu 2 |
| nitrate | mg/L | 281 | 17,4 | 41,8 | giới hạn 50 |
| sắt | µg/L | 282 | 0 | 216 | tham chiếu 200 |
| nhôm | µg/L | 281 | 0 | 52 | tham chiếu 200 |
| arsenic | µg/L | 8 | 0 | 0,31 | giới hạn 10 |
| bốn trihalomethane | µg/L | 15 | 17,6 | 80,1 | giới hạn 100 |
| tổng thuốc trừ sâu | µg/L | | | 0,082 | giới hạn 0,5 |
| calcium | mg/L | 13 | 53,4 | 65,4 | không có |
| natri | mg/L | 8 | 21,35 | 40,6 | tham chiếu 200 |

Và đây là trung vị của nitrate trong từng tháng, tính bằng mg/L.

| T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 |
| --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 17,3 | 19,2 | 23,3 | 25,0 | 19,4 | 17,4 | 15,1 | 12,1 | 6,7 | 4,3 | 6,1 | 21,9 |

**Việc cần làm.**

1. *Đơn vị trước đã.* Đổi sắt, arsenic và trihalomethane sang mg/L. Trong ba giới hạn, cái nào thấp nhất?
2. *Gần đến đâu?* Với mỗi hàng có giới hạn hoặc giá trị tham chiếu, hãy chia giá trị cao nhất cho số ấy. Xếp các hàng theo tỉ số này.
3. *Một hàng đã vượt ranh giới.* Hãy tìm nó. Ranh giới ấy là giới hạn hay giá trị tham chiếu? Bạn sẽ hỏi nhà máy điều gì?
4. *Một năm.* Vẽ các trung vị của nitrate theo tháng, bằng các chấm. Mùa nào con sông mang đến nhiều nhất? Bây giờ hãy so với giá trị cao nhất của cả năm. Vì sao nó cao hơn trung vị của mọi tháng nhiều đến thế?
5. *Một số 0 nói gì.* *E. coli* có 283 số 0, và arsenic cũng có vài số. Số "0" nghĩa là gì với một mầm bệnh được đếm, và nghĩa là gì với một chất mà phương pháp chỉ tìm thấy từ một lượng nhỏ nhất nào đó trở lên?
6. *Kiểm tra cái bảng.* Hãy cộng điện tích của các trung vị: calcium 53,4, magnesium 4,21, natri 21,35 và kali 5,49 ở một bên, hydrogencarbonate 129,3, chloride 52,9, sulfate 14,4 và nitrate 17,4 ở bên kia, tất cả tính bằng mg/L. Dương và âm có khớp nhau không?

:::

## Chúng tôi tìm thấy gì

- *Gần nhất.* Sắt đứng đầu với 1,08 lần giá trị tham chiếu. Nitrate có 0,84 giới hạn của mình, trihalomethane 0,80, độ đục 0,8. Arsenic có 0,03.
- *Hàng đã vượt.* Đó là sắt: 216 µg/L trong một mẫu ngày 8 tháng 10 năm 2025, với giá trị tham chiếu 200. Mẫu của một tuần sau thì ổn. Với lượng này, sắt không làm ai bị bệnh. Nó nói rằng một đường ống đang nhả gỉ.
- *Một năm.* Trung vị của từng tháng đi từ 4,3 mg/L vào tháng 10 đến 25,0 vào tháng 4. Giá trị đơn lẻ cao nhất, 41,8, là của tháng 2. Tên của mạng lưới trong nguồn kể ra vài nhà máy, trong đó có Villejean, Rophémel và Mézières. Trong một thành phố, nước có nguồn gốc khác nhau có thể gặp nhau, nên một tháng có mẫu cao và mẫu thấp nằm cạnh nhau.
- *Các điện tích.* Chúng tôi được 4,08 mmol/L dương và 4,19 mmol/L âm. Hai số lệch nhau chưa đến 3 phần trăm, dù các trung vị đến từ những mẫu khác nhau. Nếu một hàng sai đi mười lần thì bạn đã thấy ở đây.

**Kết quả của bạn loại bỏ điều gì.** "Nước của một thành phố có *một* giá trị nitrate." Ở thành phố này, trong một năm giá trị ấy đi từ 1,6 đến 41,8 mg/L.

**Điều mà nó không nói.** 285 mẫu không phải là toàn bộ nước của một năm. Không ai lấy mẫu ở vòi nhà bạn. Một mẫu của tháng 5 có lời ghi chú rằng đã tìm thấy vi khuẩn coliform, còn trong danh sách thì thiếu con số. Mẫu kế tiếp thì ổn. Bạn chỉ thấy điều này nếu bạn đọc cả lời ghi chú chứ không chỉ đọc các con số. Và báo cáo chỉ nói về những thứ mà người ta đã tìm. Thứ gì không ai đo thì không có trong đó.

**Thành phố của bạn.** Hãy tìm báo cáo của nhà máy nước nơi bạn sống. Nhiều nhà máy đăng nó trên trang của mình, và những nơi khác gửi cho bạn khi bạn hỏi. Hãy lấy một hàng, và tìm sáu phần của nó (@fig:tap-report).
