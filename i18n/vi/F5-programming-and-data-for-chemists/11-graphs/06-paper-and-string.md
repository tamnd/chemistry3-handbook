---
title: Giấy và dây
source: content/F5-programming-and-data-for-chemists/11-graphs/06-paper-and-string.md
source_hash: 0d7ca962
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có tấm thẻ của @alg:gph-read, và đã thấy chương trình làm theo nó. Bây giờ hãy dựng đồ thị bằng tay. Bạn cần một cái bàn, vài hình tròn bằng giấy và mấy đoạn dây ngắn.

## Nghe gì dựng nấy {#sec:gph-lab}

**Chưa có người nào làm thử.** Chúng tôi soạn bài thực hành này trên giấy, và chưa có ai chơi nó giúp chúng tôi.

**Câu hỏi.** Một người đọc to năm dòng, người kia dựng phân tử theo lời đọc mà không nhìn chữ. Rồi các bạn lấy bớt dây đi cho đến khi sợi nào cũng cần. Số sợi dây nằm cạnh bàn có khớp với $E - V + 1$ không?

Trước khi bắt đầu, hãy viết ra dự đoán của bạn: số vòng nhiều nhất trong năm dòng là ______.

:::: lab lab:gph-paper-and-string (Một người đọc, một người dựng) {kind=activity kit=kitchen adult=true materials="paper 4 pieces, coin 1 piece"}

Trò chơi này dành cho hai người từ mười tuổi trở lên. Bạn cần bốn tờ giấy, một bút chì, kéo, ít dây hoặc len, và một cái bàn. Nó mất khoảng 40 phút. Không cần chất nào cả.

::: safety

- **Trẻ nhỏ:** không cho trẻ dưới sáu tuổi chơi với các hình tròn và các sợi dây, và một người lớn ở lại trong phòng chừng nào những thứ ấy còn nằm đó. Mẩu giấy nhỏ rất dễ bị cho vào miệng.
- **Dây:** không đoạn nào dài hơn bàn tay bạn. Một sợi dây dài có thể quấn quanh cổ. Không ai quàng dây quanh cổ, quanh cánh tay hay quanh ngón tay.
- **Một người lớn** cắt các hình tròn và các sợi dây nếu bạn chưa đủ 14 tuổi, và cất kéo đi trước khi trò chơi bắt đầu.
- **Đếm:** 8 hình tròn, 10 sợi dây và đồng xu hoặc cái cúc của bước 3 được đặt lên bàn. Lúc kết thúc, đúng chừng ấy thứ trở vào phong bì. Trẻ nhỏ có thể bị hóc đồng xu hay cúc áo, nên hãy tìm cả trên sàn nhà.
- **Vứt bỏ:** giấy cho vào giấy vụn, dây cho vào rác sinh hoạt, hoặc giữ cả hai trong phong bì, ngoài tầm với của trẻ nhỏ.
- **Nếu có chuyện không ổn:** ấn một miếng vải sạch lên vết đứt. Nếu vết đứt sâu hoặc máu không ngừng chảy, hãy gọi số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

**Chuẩn bị.**

1. Người lớn cắt 8 hình tròn, rộng cỡ miệng một cái cốc. Đánh số chúng từ 1 đến 8, và chừa chỗ cho một chữ cái. Viết chữ cái bằng bút chì, để các hình tròn còn dùng lại được.
2. Người lớn cắt 10 đoạn dây, mỗi đoạn dài khoảng 10 cm.
3. Lấy một đồng xu hoặc một cái cúc làm ngón tay. Vẽ hai cái ô lên một tờ giấy, một ô cho chữ số 1 và một ô cho chữ số 2. Lấy tờ thứ hai làm chồng.
4. Viết năm dòng này lên một tấm thẻ cho người đọc.

| Dòng | Kí tự |
| -- | ---------- |
| 1 | `CCO` |
| 2 | `CC(C)O` |
| 3 | `C1CCCC1C` |
| 4 | `C1CC2CCC1C2` |
| 5 | `C1CC(C` |

**Chơi.**

5. Một bạn làm *dòng chữ*. Bạn ấy đọc một kí tự rồi chờ cho đến khi người kia nói "tiếp". Các kí tự có tên: "C", "mở ngoặc", "đóng ngoặc", "một".
6. Người kia làm *chương trình*. Bạn ấy đặt các hình tròn xuống theo thứ tự các số và làm theo @alg:gph-read. Một liên kết là một sợi dây từ hình tròn này sang hình tròn kia. Trước mỗi nước đi, hãy nói số của quy tắc.
7. Khi hết dòng, hãy nhìn cái chồng và hai cái ô. Chúng có trống không?
8. Đếm số hình tròn và số sợi dây. Viết lại.
9. Bây giờ lấy dây đi, mỗi lần một sợi. Một sợi chỉ được bỏ nếu không có nó mà mọi hình tròn vẫn dính với nhau. Đặt nó bên cạnh bàn. Dừng khi sợi nào cũng cần.
10. Sau dòng thứ ba thì đổi vai. Thu hết hình tròn và dây lại trước khi sang dòng tiếp theo.

| Dòng | Hình tròn | Dây | Dây nằm cạnh bàn | $E - V + 1$ |
| -- | -- | -- | -- | -- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |

::::

::: figure fig:gph-lab-line {fig=f5-11-lab-line-to-model width=1}
Dòng 3 trên bàn, sau năm kí tự và lúc kết thúc. Đồng xu là ngón tay, và hình tròn 1 chờ trong ô của chữ số 1.
:::

**Bạn nên tìm thấy gì.** Dòng 1 có 3 hình tròn và 2 sợi dây, dòng 2 có 4 và 3. Không bỏ được sợi nào. Dòng 3 có 6 hình tròn và 6 sợi dây, bỏ được một sợi. Dòng 4 có 7 hình tròn và 8 sợi dây, bỏ được hai.

Dòng 5 dừng quá sớm. Trên chồng còn một con số, và một hình tròn đang chờ trong ô của chữ số 1. Trên đường đi không quy tắc nào bị phạm, vậy mà dòng ấy vẫn sai. Chỉ đến cuối bạn mới thấy.

::: figure fig:gph-lab-strings {fig=f5-11-lab-string-and-rings width=1}
Dòng 4 trên bàn. Hai sợi dây nằm bên cạnh, và bảy hình tròn vẫn dính với nhau nhờ sáu sợi.
:::

**Nhìn cả chính bạn nữa.** Hãy nhìn dòng 4 trước khi bỏ sợi dây nào. Bạn thấy bao nhiêu vòng, hai hay ba? Đẩy các hình tròn sang một dáng khác. Con số bạn thấy có thay đổi không? Số dây nằm cạnh bàn thì không, và bạn thử được với những sợi khác.

Người dựng phân tử có muốn biết đó là chất gì không? Chơi hết cả trò mà không biết cũng được.

**Không thành công?** Nếu cuối cùng thừa một sợi dây, hãy xem lại dấu đóng ngoặc: đồng xu phải trở về hình tròn trên đỉnh chồng. Nếu thiếu một sợi, bạn đã quên một chữ số. Số `1` thứ hai đặt xuống một sợi dây dù không có hình tròn mới nào.

**Đổi một thứ.** Hãy vẽ một phân tử bất kì lên một tấm thẻ, có một hoặc hai vòng, rồi viết một dòng cho nó. Đọc dòng ấy cho người kia. Sau đó so thứ nằm trên bàn với hình vẽ của bạn. Trông có giống nhau không? Nếu không, các láng giềng có như nhau không?
