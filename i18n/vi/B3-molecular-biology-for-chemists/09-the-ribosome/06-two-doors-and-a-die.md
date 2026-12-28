---
title: Hai cánh cửa và một con xúc xắc
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/06-two-doors-and-a-die.md
source_hash: b9e496fa
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã chơi trò này 20 000 lần. Chưa có người nào làm bài thực hành này.

::: lab lab:rbs-two-chances (Hai cánh cửa và một con xúc xắc) {kind=activity materials="paper 4 pieces, dice 1 piece" kit=kitchen adult=true}

**Câu hỏi.** Bạn có 30 tấm thẻ đúng và 30 tấm gần đúng, cùng một phép thử tồi. Còn lại bao nhiêu tấm gần đúng sau khi phép thử được làm hai lần? Tôi đoán ______.

::: safety
- *Kéo* cắt đứt tay. Trẻ em chỉ cắt khi có người lớn ngồi bên cạnh, và không ai cầm kéo đang mở mà đi lại.
- *Không có trẻ dưới sáu tuổi và không có con vật nào* ở trong phòng, vì con xúc xắc và các mẩu giấy nhỏ có thể bị nuốt hoặc làm nghẹt thở. Không ai cho xúc xắc vào miệng. Làm xong thì tìm lại con xúc xắc, nhặt hết giấy và cất kéo đi.
- *Làm xong*, giấy bỏ vào thùng rác dành cho giấy.
- *Gọi số cấp cứu ngay* khi có người bị nghẹn hoặc không thở được. **Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số ấy vào đây trước khi bắt đầu: ______
:::

Bạn cần bốn tờ giấy, kéo, một cây bút chì và một con xúc xắc. Bài này mất khoảng 40 phút. Hai người làm nhanh hơn một người.

**Các tấm thẻ.** Gấp mỗi tờ giấy nhiều lần cho đến khi thấy 32 ô, rồi cắt rời các ô ra. Vẽ một dấu móc lên 30 tấm, đó là các ứng viên *đúng*. Vẽ một dấu sóng lên 30 tấm khác, đó là các ứng viên *gần đúng*. Viết GTP lên 40 tấm nữa. Xáo chung các dấu móc và các dấu sóng.

**Luật của một cánh cửa.** Mỗi tấm thẻ đến một cánh cửa cần một lần gieo.

- Dấu móc rơi ra khi được 1. Từ 2 đến 6 thì nó ở lại.
- Dấu sóng ở lại khi được 1. Từ 2 đến 6 thì nó rơi ra.

::: figure fig:rbs-game {fig=b3-09-two-doors-game width=1}
Sơ đồ của trò chơi. Luật ở hai cửa giống nhau. Ở giữa, mỗi tấm thẻ tốn một mảnh giấy.
:::

**Trò thứ nhất: một cánh cửa.**

1. Cho cả 60 tấm thẻ qua cửa thứ nhất. Những tấm ở lại thì bây giờ nằm trong chuỗi.
2. Đếm các dấu móc và các dấu sóng trong chuỗi, rồi ghi lại.

**Trò thứ hai: hai cánh cửa.**

3. Xáo lại cả 60 tấm thẻ. Cho chúng qua cửa thứ nhất.
4. Với mỗi tấm thẻ còn ở đó, dù là dấu móc hay dấu sóng, đặt một mảnh GTP lên chồng "đã trả".
5. Cho các tấm thẻ này qua cửa thứ hai, với những lần gieo mới.
6. Đếm các dấu móc, các dấu sóng và các mảnh GTP.

| | Dấu móc trong chuỗi | Dấu sóng trong chuỗi | Mảnh GTP đã trả |
| --- | --- | --- | --- |
| trò thứ nhất | ______ | ______ | 0 |
| trò thứ hai | ______ | ______ | ______ |

7. Với mỗi trò, lấy số dấu sóng chia cho tổng số thẻ trong chuỗi. Đó là tỉ lệ lỗi của bạn.
8. Lấy số mảnh GTP chia cho số dấu móc trong chuỗi. Đó là cái giá của một tấm thẻ đúng.
:::

Trong nhà không có xúc xắc? Hãy dùng các lần gieo này cho trò thứ hai, do một chương trình tạo ra, và đọc chúng từng dòng một. Ở mỗi cửa, cho các dấu sóng đi trước rồi đến các dấu móc.

45332 26135 45135 56164 26464 22211

25516 46132 62641 32433 12614 14421

24615 11522 31125 15154 52414 26165

## Hãy so sánh {#sec:rbs-game-compare}

*Trò thứ nhất.* Một dấu móc ở lại trong năm trên sáu lần gieo, một dấu sóng trong một trên sáu. Vậy bạn chờ đợi 25 dấu móc và 5 dấu sóng. Cứ sáu tấm thẻ thì có một lỗi.

*Trò thứ hai.* Cả hai xác suất đều bình phương lên: 25 trên 36 cho một dấu móc và 1 trên 36 cho một dấu sóng. Bạn chờ đợi 21 dấu móc và chưa đến một dấu sóng, khoảng 1 lỗi trong 26 tấm thẻ. Cánh cửa không tốt lên. Bạn đã dùng nó hai lần (@law:rbs-two-chances).

*Các con số của bạn sẽ khác.* Trong chín trên mười lần chơi, cửa thứ nhất để lọt từ 2 đến 9 dấu sóng. Sau cửa thứ hai, trong 43 trên 100 lần chơi không còn dấu sóng nào. Đó không phải là một cỗ máy hoàn hảo. Đó là một số nhỏ. Các lần gieo in ở trên cho 5 dấu sóng và 23 dấu móc sau cửa thứ nhất, và 1 dấu sóng và 15 dấu móc sau cửa thứ hai.

*Cái giá.* Bạn chờ đợi 30 mảnh GTP cho 21 dấu móc, tức 1,4 mảnh cho mỗi tấm thẻ đúng. Ribosome trả ít nhất một GTP cho phép thử của mỗi amino acid (@sec:rbs-price). Những gì rơi ra sau khi đã trả thì tính thêm vào. Và hãy nhìn xem ai rơi ra ở cửa thứ hai của bạn: khoảng 4 dấu móc và 4 dấu sóng. Một nửa những gì lần nhìn thứ hai vứt đi vốn là đúng.

*Vì sao phải trả tiền?* Hãy chơi mà không có mảnh GTP nào, và nghĩ xem một mảnh thay cho điều gì: lối về đã đóng. Không có nó, các tấm thẻ từ bên ngoài sẽ vào phòng thứ hai bằng cửa sau. Những tấm này chưa bao giờ thấy cửa thứ nhất. Với chúng, cửa thứ hai là cửa duy nhất, và bạn quay lại trò thứ nhất.

## Trò chơi này bỏ ra ngoài điều gì {#sec:rbs-game-limits}

*Sáu mặt là quá ít.* Trong ribosome, hai loại khác nhau nhiều hơn 5 trên 1 rất nhiều, và phần lớn ứng viên ở bên ngoài thì sai hẳn. Với các con số thật, bạn sẽ cần hàng nghìn tấm thẻ mới thấy được một lỗi.

*Không có đồng hồ.* Tấm thẻ của bạn được gieo một lần ở mỗi cửa. Một ứng viên thật ở lại hay rơi ra vào bất kì lúc nào, và cỗ máy định xem nó đợi bao lâu (@sec:rbs-one-test). Bạn có thể đưa điều này vào trò chơi bằng cách nào? Hãy thử: một cánh cửa kiên nhẫn đòi hai lần gieo, và một tấm thẻ phải ở lại trong cả hai. Điều gì xảy ra với các dấu sóng, với các dấu móc, và với thời gian?

*Các dấu móc rơi ra không mất.* Một RNA vận chuyển đúng rơi ra thì vẫn còn món hàng. Nó trôi đi rồi lại đến. Trong trò chơi của bạn, nó nằm trong thùng rác. Chỉ có mảnh GTP là mất hẳn.
