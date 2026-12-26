---
title: Mười lăm phút im lặng
source: content/F5-programming-and-data-for-chemists/13-one-command/06-fifteen-minutes-of-silence.md
source_hash: cf3718ba
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn sẽ làm hai việc. Trước hết, bạn tự tay làm lại hình của bài báo. Rồi bạn cho nó đi, và làm điều khó nhất đối với một người đã biết câu trả lời: không nói gì cả.

## Cái hình là của bạn {#sec:onc-milestone}

Đây là cột mốc cuối cùng của tập sách. Bạn cần một máy tính có Go, và kho mã đi cùng sách. Nếu bạn không có máy tính, hãy làm các bước 2 và 3 bằng bút chì. Chúng chỉ cần những dòng được in ở đây.

::: lab lab:onc-one-command (Hình 2 của một bài báo, được làm lại) {kind=data data=frere-enzyme}
**Bài thực hành với máy tính hoặc trên giấy.** Bạn làm việc với những số đo đã có từ nhiều năm trước, và không với gì khác. **Chưa có người nào làm thử.** Các kết quả in ra là từ lần chạy của chính chúng tôi.

1. Hãy xem `data/P4/frere-enzyme`. Những tệp nào do thiết bị đo làm ra, những tệp nào do con người viết, và tệp nào là danh sách tổng kiểm tra? Tính tổng kiểm tra của `extract/readings.csv` bằng lệnh có sẵn trên máy của bạn (@sec:onc-can-say), rồi so tám kí tự đầu với 681c1c51.
2. Chọn một lần đo. Đây là lần đo 1003: độ hấp thụ ở cuối là 1,22, và đây là ba số đo của nó.

| thời gian tính bằng s | 0 | 48 | 51 |
| -- | --: | --: | --: |
| độ hấp thụ | 0,2678 | 0,5154 | 0,5301 |

   Hãy tính lượng phẩm màu lúc đầu, lượng còn lại sau 48,9 giây, tốc độ trung bình theo µmol/L mỗi phút, và $\ln(\text{đầu}/\text{còn lại})$ mỗi phút.
3. Tìm lần đo 1003 trong bảng `rates.csv` bên dưới và kiểm tra các con số của bạn. Rồi dùng bút chì đặt chấm ấy vào đồ thị A và đồ thị C của @fig:onc-paper. Nó có nằm trên đường cong không?
4. Gõ một lệnh duy nhất ấy, `go run ./F5/cmd/13-rebuild`, trong thư mục `examples`. So màn hình của bạn với @ex:onc-frere, và so những kí tự đầu của năm tệp với danh sách bên dưới.
5. Bỏ đi một trong các kết quả: xoá `made/table.txt`. Rồi gõ lệnh lần nữa. Mọi thứ đã trở lại chưa?
6. Thay đổi một điều theo ý bạn: một hạt giống khác, hoặc bỏ đi một số lượng số đo khác. Trước hết hãy viết ra điều bạn dự đoán. Sau đó ghi một bước vào lịch sử của bạn, với một câu.
:::

Cái bảng bạn cần cho bước 3 có một dòng cho mỗi lần đo. Đây là sáu dòng trong số đó.

```text
run,line,start_uM,rate_uM_per_min,log_per_min
201,18,10.91,7.06,0.920
403,179,22.00,11.77,0.703
602,245,35.37,15.81,0.556
801,313,54.27,18.91,0.410
1002,378,67.09,22.17,0.385
1003,400,63.48,20.61,0.377
```

Còn đây là danh sách cho bước 4, với tám kí tự đầu trong 64.

```text
9702200f  rates.csv
b141a5d7  rate.svg
98f9e113  straight.svg
41372758  whole.svg
80ad16f9  table.txt
```

::: figure fig:onc-lab-page {fig=f5-13-lab-rebuild-page width=1}
Những gì bạn nên thấy ở cuối: các hằng số trên màn hình, năm tệp, và những kí tự đầu của tổng kiểm tra.
:::

*Không thành công?* Nếu chương trình không tìm thấy các số đo, bạn đang đứng ở một thư mục khác: `examples` mới là chỗ đúng. Nếu tổng kiểm tra của một kết quả lại khác, đừng vứt kết quả ấy đi. Hãy xem `table.txt` trước. Nếu các hằng số vẫn như thế thì chỉ có một chữ số hoặc một chỗ xuống dòng khác đi, và bạn đã tìm ra một điều thuộc về @sec:onc-other-machine. Hãy cho chúng tôi biết đó là máy tính nào.

*Nó cho thấy điều gì?* Rằng con đường từ các số đo đến hai hằng số đúng là con đường đã được ghi ra. Nó không cho thấy enzyme quả thật có những hằng số ấy. Nằm dưới bài báo và nằm dưới màn hình của bạn là cùng những số đo.

## Người bạn và chiếc đồng hồ {#sec:onc-friend}

**Chưa có người nào làm thử.** Bài thực hành này chưa ai từng làm. Bạn sẽ là người đầu tiên biết mười lăm phút dài bao nhiêu.

:::: lab lab:onc-a-stranger-types-it (Một người lạ gõ lệnh) {kind=activity kit=kitchen adult=true materials="paper 2 pieces"}

Bạn cần một người bạn từ mười tuổi trở lên, một máy tính không phải của bạn, một chiếc đồng hồ, hai tờ giấy và một cây bút chì. Dùng thư mục của chương này là được. Một thư mục của riêng bạn thì hay hơn, ví dụ thư mục về cái cốc của bạn từ @lab:cur-cup-for-an-hour. Nếu không có máy tính thứ hai, hãy chơi trên giấy: in trang đầu và danh sách các tệp ra, rồi để người bạn nói mình sẽ làm gì. Bài này mất nửa giờ.

::: safety

- **Dây điện và cốc:** không để đồ uống nào trên bàn có máy tính. Dây điện chạy ở chỗ không ai đi qua.
- **Mật khẩu:** ai có mật khẩu thì tự mình gõ, còn người kia nhìn đi chỗ khác. Đừng gửi thư mục cho người bạn không quen biết. Nếu bạn dưới 14 tuổi, một người lớn trong nhà phải đồng ý trước khi bạn chép bất cứ thứ gì vào một máy tính.
- **Mắt và lưng:** sau mười lăm phút, cả hai đứng dậy và nhìn ra ngoài cửa sổ một lúc.
- **Trẻ nhỏ:** không để trẻ dưới sáu tuổi ngồi ở bàn có bút chì và dây điện.
- **Vứt bỏ:** bỏ hai tờ giấy vào chỗ giấy vụn, nếu bạn không giữ chúng cùng cuốn sổ.
- **Nếu có chuyện không ổn:** không chạm vào phích cắm đang nóng hoặc đang bốc khói. Hãy rời khỏi phòng và đưa mọi người cùng ra, gọi một người lớn, và hãy gọi số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 114 khi có khói hoặc cháy và 115 khi có người bị thương, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Chuẩn bị.**

1. Viết lên tờ thứ nhất: *Chúng ta kiểm tra cái thư mục chứ không kiểm tra bạn. Mỗi câu bạn phải hỏi là một lỗi của tôi. Bạn dừng lúc nào cũng được.* Hãy đọc to cho người bạn nghe, và hãy nghĩ đúng như thế.
2. Đưa thư mục, và không đưa gì khác. Đừng mở nó giúp người bạn. Đừng nói trong đó có gì.
3. Nói người bạn cần đi đến đâu: "Hãy làm ra các kết quả, rồi nói cho tôi biết con số của $K_\mathrm{M}$."

**Ngồi yên.**

4. Bấm đồng hồ. Ngồi ở chỗ bạn nhìn thấy màn hình mà không với tới bàn phím.
5. Ghi lại từng câu hỏi, đúng từng chữ, và ghi cả phút. Cũng hãy ghi lại những chỗ người bạn dừng lâu đến mức bạn sốt ruột. Đừng trả lời. Hãy nói: "Tôi đang ghi lại."
6. Sau mười lăm phút, đồng hồ kết thúc buổi thử, dù đang ở giữa một bước. Bây giờ bạn được nói.

**Sau đó.**

7. Hãy nói lời cảm ơn.
8. Xem lại tờ giấy của bạn. Với mỗi câu hỏi, hãy viết một dòng cho trang đầu, hoặc đổi một cái tên. Rồi nhờ người bạn đọc trang mới, và chỉ nói xem những câu hỏi nào đã hết.

::::

Trong phòng rất yên lặng, và bạn sẽ thấy khó chịu. Đến phút thứ ba, người bạn đọc nhầm tệp, và tay bạn tự nhúc nhích. Hãy để nó trên bàn. Mỗi lời bạn nói ra lúc này là một lời mà người lạ tiếp theo sẽ không được nghe.

**Chúng tôi dự đoán điều gì.** Ở đây chúng tôi không có con số nào, vì chưa ai làm bài này. Từ những gì người ta biết về thư mục của người khác, chúng tôi đoán rằng câu hỏi đầu tiên đến trong hai phút đầu, rằng nó hỏi về một điều bạn tưởng là quá đơn giản nên không ghi, và rằng trang đầu sẽ dài thêm ba đến sáu dòng.

**Hãy nghĩ thêm.** Câu hỏi nào làm bạn ngạc nhiên nhất? Có câu nào chính bạn cũng không trả lời được không? Và nếu chỉ đọc lại trang của mình một lần nữa, bạn có tìm ra nó không?

::: check chk:fifteen-minutes-of-silence
1. Ở bước 5 của @lab:onc-one-command bạn đã xoá một kết quả. Vì sao việc đó không có gì mạo hiểm, và việc gì thì có?
2. Sau bốn phút, người bạn hỏi: "Có hai tệp tên là `run`, tệp nào đây?" Bạn sửa dòng nào, hoặc đổi cái tên nào?
3. Vì sao bạn không nên thử trang ấy lần thứ hai với cùng người bạn đó và cùng chiếc đồng hồ đó?
4. Người bạn đi đến con số trong ba phút mà không hỏi câu nào. Thư mục của bạn đã hoàn hảo chưa?
:::

Hãy trở lại đầu chương. Một người lạ gõ lệnh. Với thư mục này, bây giờ bạn đã biết câu trả lời.
