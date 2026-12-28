---
title: Những chất rắn lặng dần
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/index.md
source_hash: 7c8233b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tạp chí năm 1907 có một cái bảng mười hai dòng về kim cương. Ở mỗi dòng, một mol nguyên tử carbon (cacbon) ấm lên một độ. Ở −51 °C, việc ấy tốn 3,2 jun. Ở 985 °C, nó tốn 23 jun. Cũng viên đá ấy, cũng một độ ấy, mà cần nhiệt nhiều gấp bảy lần.

Đó là chuyện khó xử. Một quy tắc từ năm 1819 nói rằng một mol nguyên tử của nguyên tố rắn nào cũng cần gần như cùng một lượng nhiệt, chừng 25 jun cho một độ [@petit1819]. Chì nghe theo, đồng và sắt cũng thế. Kim cương thì không.

::: figure fig:qui-opening {fig=p6-08-opening-page-of-1907 width=1}
Mười hai dòng về kim cương, xếp chữ lại từ trang 190 của bài báo [@einstein1907]. Cột thứ ba là của chúng tôi: vẫn các nhiệt ấy, tính bằng jun. Trong cột cuối của trang có một con số in sai, và lát nữa bạn sẽ tìm ra nó.
:::

Tác giả của trang này 27 tuổi, làm việc ở văn phòng bằng sáng chế tại Bern [@nobeleinstein2026]. Ông không đo gì cả. Mười hai con số ấy lấy từ một cuốn sách bảng số. Ông lấy *một* trong mười hai dòng, rút ra một con số, rồi với con số ấy viết ra mười một dòng còn lại.

Đó là con số nào? Và vì sao khi lạnh kim cương lại dè dặt, còn chì thì không? Bạn đã có đủ các phần của câu trả lời. Bạn biết một cái thang có các bậc bằng nhau, và bạn biết một bậc đầu tiên cao gây ra điều gì.

::: figure fig:qui-three-views {fig=p6-08-three-views-diamond width=1}
Kim cương theo ba cách nhìn. Trái: một viên đá đã mài. Giữa: các nguyên tử carbon giữ nhau như những quả cầu gắn vào lò xo cứng. Phải: cái thang của một lò xo, có bậc đầu tiên cao hơn $kT$ nhiều.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói 25 jun ấy từ đâu ra, và dự đoán nhiệt dung của một kim loại hay một muối mà không cần bảng;
- chỉnh một bậc cho khớp với mười hai nhiệt dung đo được của kim cương, và nói con số ấy cho biết gì về các liên kết của nó;
- nói vì sao khi lạnh thì một bậc chung cho mọi nguyên tử là sai;
- đếm các nốt của một tinh thể, và từ phép đếm ấy tìm ra luỹ thừa bậc ba của nhiệt độ;
- nói ở 0 K cái gì lặng đi và cái gì thì không.

## Bạn đã sẵn sàng chưa?

1. Một cái thang có các bậc $k\theta_\mathrm{v}$. Ở nhiệt độ nào thì nó đạt một nửa nhiệt dung đầy đủ?
2. Một chuyển động có hai bình phương mang bao nhiêu năng lượng khi đang thức?
3. Ta đã đếm các trạng thái của một nguyên tử trong hộp bằng cách nào?
4. Một tinh thể lạnh có $C_p = aT^3$. Entropy của nó là bao nhiêu?

Các câu trả lời là: ở chừng $\theta_\mathrm{v}/3$ (@sec:stp-ladder). $kT$, mỗi bình phương một nửa (@sec:stp-squares). Như các điểm của một mạng lưới trong một phần tám quả cầu (@der:mon-states-below). Một phần ba nhiệt dung của nó (@der:low-cube-law-third).

## Dự đoán

Muối ăn có hai loại nguyên tử. Một mol $\ce{NaCl}$ ấm lên một độ. Việc này tốn chừng 25, 50 hay 75 jun? Hãy viết con số của bạn kèm một lí do. Rồi đoán thêm một điều nữa: một mol nguyên tử chì có cần nhiều nhiệt hơn một mol nguyên tử nhôm không, vì chì nặng đến thế?
