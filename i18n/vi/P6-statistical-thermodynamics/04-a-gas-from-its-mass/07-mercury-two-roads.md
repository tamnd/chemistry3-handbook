---
title: Hai con đường đến thuỷ ngân
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/07-mercury-two-roads.md
source_hash: a16466e9
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong @ex:mon-mercury, bạn đã thấy con đường đi xuống. Bây giờ hãy tự đi cả hai con đường, với các con số của năm 1951. Rồi hãy vặn thử các núm. Con số nào sai thì khoảng hở khép lại?

::: lab lab:mon-mercury-two-roads (Một chất lỏng, hai con đường) {kind=data data=P6/mercury-1951}

Tất cả công việc là làm với các con số. Không cần chút thuỷ ngân nào, và trên bàn của bạn không nên có. Các con số lấy từ một bài báo [@douglas1951]. Bài ấy dùng calo, và một calo là 4,184 J. Theo đơn vị này, hằng số khí là 1,98719 cal/(mol K).

*Áp suất hơi* gần điểm sôi, theo phương trình mà Beattie, Blaisdell và Kaminsky đã khớp vào số đo của họ:

| Áp suất tính bằng mmHg | 740 | 750 | 760 | 770 | 780 |
| ------------------ | ------: | ------: | ------: | ------: | ------: |
| Nhiệt độ tính bằng °C | 355,102 | 355,845 | 356,580 | 357,307 | 358,026 |

*Nhiệt dung của chất lỏng* dưới áp suất hơi của chính nó. Nó lấy từ nhiệt của những vỏ nhỏ chứa thuỷ ngân nóng, thả rơi vào một nhiệt lượng kế nước đá. Giá trị ở −38,88 °C là ngoại suy:

| Nhiệt độ tính bằng °C | −38,88 | 0 | 100 | 200 | 300 | 356,58 |
| ----------------------- | -----: | -----: | -----: | -----: | -----: | -----: |
| Nhiệt dung tính bằng cal/(mol K) | 6,7578 | 6,6967 | 6,5752 | 6,5050 | 6,4840 | 6,4922 |

*Từ vùng lạnh*: chất rắn có 14,34 cal/(mol K) ở −38,88 °C, theo các nhiệt dung đo xuống đến 3 K. Sự nóng chảy thêm 2,38 cal/(mol K).

1. *Chất khí.* Tính entropy của hơi ở 356,58 °C và 760 mmHg (101 325 Pa), với nguyên tử nặng 200,59 u.
2. *Bước nhảy.* Tìm độ dốc của áp suất hơi ở 760 mmHg từ hai điểm 750 và 770. Với độ dốc ấy, tính $\Delta H/T$ cho hơi lí tưởng.
3. *Sự nguội đi.* Với mỗi hai số kề nhau trong bảng thứ hai, lấy trung bình, nhân với $\ln(T_2/T_1)$, rồi cộng lại. Bạn được entropy mà chất lỏng mất đi trên đường xuống.
4. *Con đường đi xuống.* Còn lại bao nhiêu cho chất lỏng ở −38,88 °C?
5. *Con đường đi lên.* Cộng hai con số từ vùng lạnh. Khoảng hở lớn bao nhiêu?
6. *Vặn các núm.* Con đường đi xuống thay đổi thế nào khi độ dốc của áp suất hơi lớn hơn 1 %? Khi mọi nhiệt dung của chất lỏng lớn hơn 1 %? Khi khối lượng nguyên tử lớn hơn 1 %? Bạn phải vặn mỗi núm bao xa thì khoảng hở mới khép lại?

:::

Hãy làm xong phần của mình rồi mới đọc tiếp.

| Bước | J/(K mol) |
| :-------------------------------------------- | -----------: |
| khí ở 356,58 °C, từ khối lượng | 190,40 |
| bước nhảy, từ độ dốc 13,68 mmHg/K | −94,25 |
| chất lỏng nguội đi | −27,25 |
| chất lỏng ở −38,88 °C, con đường đi xuống | 68,90 |
| chất rắn, và sự nóng chảy | 60,00 + 9,96 |
| chất lỏng ở −38,88 °C, con đường đi lên | 69,96 |

Table: Cả hai con đường với phép tính đơn giản của bài thực hành này.

**Khoảng hở.** Ở đây là 1,1 J/(K mol). Trong bài đọc là 0,9, vì các tác giả đã hiệu chỉnh bước nhảy. Chất lỏng cũng chiếm một ít chỗ, và hơi không hoàn toàn lí tưởng. Điều đó làm bước nhảy nhỏ đi 0,15 J/(K mol).

**Các núm.** Một phần trăm của độ dốc dời con đường đi xuống 0,94, và một phần trăm của các nhiệt dung dời 0,27. Một phần trăm của khối lượng dời 0,12. Muốn khép khoảng hở thì độ dốc phải lớn quá 1,1 %, hoặc các nhiệt dung của chất lỏng lớn quá 4 %, hoặc khối lượng nhỏ quá 9 %. Các tác giả tin áp suất ở điểm sôi đến 0,03 %, và tin nhiệt dung chất lỏng do chính họ đo đến 0,3 % trong phần lớn khoảng đo. Khối lượng thì còn được biết tốt hơn thế. Vậy ba núm này không còn chỗ để vặn.

**Còn lại gì?** Con đường đi lên. Entropy của chất rắn là 60 J/(K mol), và một phần trăm của nó là 0,6. Vậy các nhiệt dung cũ chỉ cần sai 1,5 đến 2 % là đủ. Các tác giả viết rằng họ cũng nghi ngờ chúng. Nhưng một mối nghi ngờ không phải là một phép đo. Một bảng số trung thực ghi 69,0 và 70,0, và nói rằng chưa ai giải thích được khoảng hở *ở đây*.

## Tìm hằng số Planck {#sec:mon-find-h}

Vặn thêm một lần nữa. Giả sử không ai biết $h$. Khi ấy con đường đi lên cùng với hơi sẽ cho ta hằng số ấy. Hãy đi từ chất rắn lên đến hơi mà chỉ dùng nhiệt: $69{,}96 + 27{,}24 + 94{,}10 = 191{,}30$ J/(K mol). Đặt số này vào công thức của chất khí rồi tìm $h$ nào thì khớp. @exr:mon-find-h đề nghị bạn làm việc đó. *Một hằng số vốn lấy từ ánh sáng của các vật nóng lại hiện ra từ một dây đốt và một áp kế.* Đó là việc Otto Sackur và Hugo Tetrode đã làm với thuỷ ngân năm 1912. Phần ghi chú kể câu chuyện ấy.
