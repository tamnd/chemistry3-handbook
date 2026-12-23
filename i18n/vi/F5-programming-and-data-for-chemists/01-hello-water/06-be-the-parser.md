---
title: Bạn là bộ phân tích cú pháp
source: content/F5-programming-and-data-for-chemists/01-hello-water/06-be-the-parser.md
source_hash: 9f0ff132
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã đọc sáu quy tắc, và trông chúng thật dễ. Bây giờ hãy làm cái máy trong nửa giờ. Không có cách nào tốt hơn để biết các quy tắc còn bỏ sót điều gì.

## Khe hở và những cái đĩa nhỏ {#sec:hlo-lab}

**Chưa có người nào làm thử.** Chúng tôi lên kế hoạch cho bài thực hành này trên giấy, và chưa có ai chơi thử nó giúp chúng tôi.

**Câu hỏi.** Sáu cái nhãn đang chờ trên các dải giấy. Các quy tắc trong @alg:hlo-parse sẽ biến mỗi dải thành một danh sách nguyên tử. Dải đầu tiên mà không quy tắc nào còn dùng được là dải nào?

Hãy ghi lời đoán của bạn trước khi bắt đầu: dải số ______.

:::: lab lab:hlo-be-the-parser (Một người đọc, một người tuân lệnh) {kind=activity kit=kitchen adult=true materials="paper 5 pieces"}

Trò chơi dành cho hai người từ mười tuổi trở lên. Nếu không có ai chơi cùng, bạn tự kéo dải giấy và nhớ đừng nhìn trước. Bạn cần năm tờ giấy, một cây bút chì, một cái kéo và ba cái đĩa nhỏ mà không ai tiếc, hoặc thay đĩa bằng ba tờ giấy. Cả trò chơi mất khoảng 40 phút. Không cần hoá chất nào. Các công thức chỉ là chữ trên giấy.

::: safety

- **Trẻ nhỏ:** không để trẻ dưới sáu tuổi chơi với các dải giấy và mẩu giấy, và một người lớn ở lại trong phòng chừng nào chúng còn bày ra đó. Trẻ cho giấy vụn vào miệng rất nhanh. Cuối buổi, hãy đếm lại các mẩu giấy.
- **Người lớn** cắt các dải giấy và khe hở nếu bạn dưới 14 tuổi, và cất kéo đi trước khi trò chơi bắt đầu.
- **Đĩa có thể vỡ.** Hãy đặt đĩa ở giữa bàn. Nếu có cái nào vỡ, người lớn quét mảnh vỡ bằng chổi và đồ hốt rác, và không ai đi chân trần ở đó cho đến khi dọn xong.
- **Vứt bỏ:** tất cả giấy bỏ vào giấy vụn.
- **Nếu có chuyện không ổn:** ép một miếng vải sạch lên vết đứt. Nếu vết đứt sâu hoặc máu không ngừng chảy, hãy gọi số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Chuẩn bị.**

1. Viết sáu công thức lên sáu dải giấy, mỗi ô một kí tự, các ô rộng bằng nhau. Mỗi chữ thường có một ô riêng, mỗi chữ số cũng vậy.

| Dải | Công thức |
| -- | ---------------- |
| 1 | `CO2` |
| 2 | `Al(OH)3` |
| 3 | `Mg(HCO3)2` |
| 4 | `((CH3)3Si)2O` |
| 5 | `Na2SO4·10H2O` |
| 6 | `Ca(OH2` |

2. Người lớn cắt một khe trên một tờ giấy, rộng bằng một ô. Luồn dải giấy xuống dưới sao cho chỉ thấy một kí tự.
3. Chép sáu quy tắc lên một tấm thẻ, và xé một tờ giấy thành ba mươi mẩu.

**Chơi.**

4. Một người làm *dải giấy*. Người này biết công thức, kéo dải giấy đi một ô mỗi khi người kia nói "tiếp", ngoài ra không nói gì. Ô nào đã qua thì không quay lại.
5. Người kia làm *chương trình*. Người này nhìn vào khe và làm theo tấm thẻ. Một cái đĩa là một danh sách. Những gì có trong danh sách thì viết lên các mẩu giấy nằm trong đĩa. Trước khi chạm vào đĩa, hãy nói số của quy tắc cho phép bạn làm thế.
6. Nếu cần biết tiếp theo có chữ thường hay chữ số không, bạn được nói "tiếp" rồi nhìn. Việc đó được phép. Nói "cái này tôi biết, đó là hydroxide" thì không.
7. Nếu không quy tắc nào dùng được, hãy dừng lại. Ghi lại số của dải, vị trí và kí tự. Rồi sang dải tiếp theo.
8. Đổi vai sau dải thứ ba.

| Dải | Trong đĩa cuối cùng có gì | Dừng ở vị trí | Vì sao |
| -- | ---------------- | -- | ---------------- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |

::::

::: figure fig:hlo-lab-cards {fig=f5-01-lab-cards width=1}
Mặt bàn khi đang chơi dải 2. Đĩa dưới có Al 1, đĩa trên có O 1, và khe cho thấy kí tự tiếp theo.
:::

@fig:hlo-lab-cards cho thấy mặt bàn giữa một ván, còn @fig:hlo-lab-table cho thấy dải 2 diễn ra thế nào, nếu mỗi bước đều gọi tên quy tắc của nó.

::: figure fig:hlo-lab-table {fig=f5-01-lab-parser-table width=1}
Bảng đã điền cho $\ce{Al(OH)3}$. Cột thứ ba ghi số của các quy tắc.
:::

**Bạn sẽ tìm thấy gì.** Bốn dải đầu chạy được. Dải 1 cho C 1 và O 2. Dải 2 cho Al 1, O 3, H 3. Dải 3 cho Mg 1, H 2, C 2, O 6. Dải 4 cho C 6, H 18, Si 2, O 1, và bạn cần cả ba cái đĩa cho nó. Ở dải 5 bạn mắc kẹt tại vị trí 7, vì không quy tắc nào nói lời nào về dấu chấm. Dải 6 thì khác. Kí tự nào của nó cũng có một quy tắc. Nhưng khi dải giấy đã hết, trên bàn còn hai cái đĩa chứ không phải một, mà lúc cuối thì phải còn một. Điều đó viết ở dưới các quy tắc trong @alg:hlo-parse, và không có trên tấm thẻ của bạn.

Vậy một bộ quy tắc có thể thất bại theo hai kiểu. Nó gặp một thứ nó không biết, hoặc nó đi đến hết và còn thừa lại thứ gì đó. Một chương trình tốt để ý cả hai.

**Hãy nhìn cả chính mình.** Bạn có gấp đôi hay gấp ba một danh sách mà không có quy tắc nào bảo thế, vì bạn biết hydroxide là gì? Bạn có muốn nói "à, thiếu một dấu ngoặc" ngay tại vị trí 3 của dải 6? Ở vị trí 3 thì chưa ai biết được điều đó. Người ta rất dễ giúp các quy tắc một tay mà không hay. Máy tính thì không bao giờ.

**Không thành công?** Nếu một số đếm quá nhỏ, hãy xem lại chỗ đóng ngoặc: quy tắc 6 lấy *tất cả* mẩu giấy trong đĩa trên cùng, chứ không chỉ mẩu cuối. Nếu bạn bị rối ở dải 4, hãy nói to số đĩa sau mỗi dấu ngoặc: hai, ba, hai, một.

**Thay đổi một điều.** Hãy viết quy tắc thứ bảy cho dấu chấm, để dải 5 chạy được. Rồi để người kia thử nó với `CuSO4·5H2O`, và bạn không giúp gì cả. Quy tắc của bạn là tốt khi nó chạy được với một người chưa hề nói chuyện với bạn. (@sec:hlo-number-in-front có quy tắc của chúng tôi.)
