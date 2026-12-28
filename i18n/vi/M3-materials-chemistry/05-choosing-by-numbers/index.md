---
title: Chọn bằng con số
source: content/M3-materials-chemistry/05-choosing-by-numbers/index.md
source_hash: d4c2ac1b
translator: agent:vi-2026-12
reviewed_by: ""
---
Hai người bạn muốn dựng một cái lều nhỏ, và lều cần một cây sào. Cây sào sẽ nằm trên hai giá đỡ cách nhau 50 cm. Ở giữa, nó phải mang 100 N, cỡ trọng lượng của một xô nước, và ở đó nó được võng xuống 10 mm, không hơn. Họ đánh cuộc: *ai tìm được cây sào nhẹ hơn?*

Người bạn thứ nhất mở một cái bảng và tìm kim loại cứng vững nhất trong đó. Đó là thép, với môđun 200 GPa. Người thứ hai cười, đi ra kho và quay lại với một cây gậy gỗ thông. Môđun của nó là 9,2 GPa, nhỏ hơn hai mươi hai lần (@fig:idx-opening).

::: figure fig:idx-opening {fig=m3-05-opening-a-bet width=1}
Cuộc đánh cuộc. Hai người bạn và cái lều là do chúng tôi nghĩ ra. Hai môđun là số đo được [@milhdbk1994a; @woodhandbook2021].
:::

Ai thắng? Bạn có thể cưa, bào, cân rồi sẽ biết. Nhưng có hàng nghìn vật liệu, và chẳng ai cưa hết chúng. *Có công thức nào nói được điều đó trước khi ai đó cầm lấy cái cưa không?*

Có, và công thức ấy ngắn. Trong đó chỉ có hai con số của vật liệu, là môđun và khối lượng riêng. Điều bất ngờ là chúng không đứng thành một phép chia đơn thuần. Có một dấu căn chen vào, và chính dấu căn định đoạt cuộc đánh cuộc.

::: figure fig:idx-three-views {fig=m3-05-three-views-a-pole width=1}
Một cây sào bị uốn, nhìn theo ba cách. Mắt thấy một đường cong. Bên trong, các hàng nguyên tử ở phía trên sát lại gần nhau, còn các hàng ở phía dưới xa nhau ra. Các phương trình cho biết nó cứng vững đến đâu và nặng bao nhiêu.
:::

Nhiều người chọn vật liệu như người bạn thứ nhất. Họ tìm con số lớn nhất trong một danh sách. Chương này cho bạn thấy vì sao một danh sách như thế không có câu trả lời, chừng nào chưa ai nói chi tiết phải *làm gì*. Mỗi chi tiết có một công việc, và công việc quyết định.

## Mục tiêu

Sau chương này, bạn có thể:

- viết công việc của một chi tiết thành bốn dòng: chức năng, điều kiện, mục đích và kích thước tự chọn;
- khử kích thước tự chọn khỏi hai phương trình và được một con số xếp thứ hạng mọi vật liệu;
- đọc một bản đồ của mọi chất rắn, và đặt lên đó một đường thẳng tìm ra những chất tốt nhất;
- kiểm tra xem một chi tiết đủ cứng vững có qua được điều kiện thứ hai là độ bền không;
- tính xem một cái ống, một nếp gấp hay một khối xốp tiết kiệm được bao nhiêu;
- chọn với hai mục đích, khối lượng và giá, rồi viết ra lí do *và* điều còn ngờ.

## Bạn đã sẵn sàng chưa?

1. Một thanh thép và một thanh cao su có cùng kích thước. Bạn kéo cả hai bằng cùng một lực. Thanh nào dài ra nhiều hơn, và con số nào của vật liệu nói điều đó?
2. *Cứng vững* và *bền* khác nhau ở chỗ nào?
3. Hãy giải $S = c\,r^4$ để tìm $r^2$.
4. Trên giấy có luỹ thừa của mười ở cả hai trục, một đường thẳng đi lên hai luỹ thừa trong lúc nó đi sang phải một luỹ thừa. Độ dốc của nó là bao nhiêu, và nó cho thấy loại phương trình nào?

Đây là các câu trả lời. Ở câu 1 là cao su, và con số ấy là môđun Young $E$. Ở câu 2, *cứng vững* cho biết một vật nhường ít đến đâu, còn *bền* cho biết nó chịu nổi ứng suất nào. Ở câu 3 là $r^2 = (S/c)^{1/2}$. Ở câu 4, độ dốc là 2, và $y = c\,x^2$ (@sec:plt-ticks-log).

::: informal (Những gì bạn cần biết về môđun và độ bền)
Kéo một thanh bằng lực $F$. Ứng suất là lực chia cho tiết diện, $\sigma = F/A$. Biến dạng là độ dãn chia cho chiều dài. Khi kéo nhẹ, hai thứ tỉ lệ với nhau, và hệ số là môđun Young: $\sigma = E\,\varepsilon$ (@def:tou-young-modulus). Ta ghi $E$ bằng GPa, tức là một tỉ niutơn trên mỗi mét vuông. Giới hạn chảy $\sigma_\mathrm{y}$ là ứng suất mà từ đó kim loại cong luôn, không trở lại nữa (@def:tou-yield). Ta ghi nó bằng MPa. Gốm hay gỗ thì không cong luôn mà gãy, và khi ấy ta lấy ứng suất lúc gãy. Cả ba đều thuộc về *vật liệu*, chứ không thuộc về kích thước của mẩu vật.
:::

## Dự đoán

Hai cây sào làm công việc của cuộc đánh cuộc, và cả hai võng đúng 10 mm. Một cây bằng thép, cây kia bằng gỗ thông. Cây gỗ thông nặng bao nhiêu?

- Nặng gấp ba cây thép. Gỗ thông dễ nhường đến mức bạn cần một cây gậy to.
- Nặng bằng nhau. Được lợi ở khối lượng riêng thì mất ở độ cứng vững.
- Bằng khoảng một phần tư cây thép.

Hãy viết ra lựa chọn của bạn và một lí do. Câu trả lời ở @sec:idx-pole-bent.
