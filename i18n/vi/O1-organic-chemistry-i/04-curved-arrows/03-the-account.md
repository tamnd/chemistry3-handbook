---
title: Sổ thu chi
source: content/O1-organic-chemistry-i/04-curved-arrows/03-the-account.md
source_hash: 0ae892ca
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cửa hàng có một quy tắc hay cho buổi tối. Tiền trong hộp phải bằng tiền lúc sáng, cộng tiền đã vào, trừ tiền đã ra. Nếu không bằng, có ai đó đã làm sai, và không cần biết sai với khách nào. Bạn có thể kiểm tra một giai đoạn trong hoá học theo cách ấy. Bạn không cần biết phản ứng. Bạn chỉ cần đếm.

## Ba dòng phải khớp {#sec:psh-account-lines}

Một giai đoạn chuyển các cặp electron đi chỗ khác. Nó không tạo ra electron và không làm mất electron. Vậy có hai tổng không thể thay đổi, và một giới hạn mà nguyên tử nào cũng phải giữ.

::: law law:psh-conserved (Hai tổng) {lean="none: một quy tắc để vẽ; phép đếm cho một giai đoạn cụ thể do chương trình kiểm tra làm"}
Trong mỗi giai đoạn của một cơ chế, số electron lớp ngoài cùng trước và sau bằng nhau. Tổng của mọi điện tích cũng vậy.
:::

Giới hạn thì là giới hạn của Tập F4, Chương 4. Một nguyên tử carbon, nitơ hay oxygen có chỗ cho 8 electron lớp ngoài cùng, và một nguyên tử hydrogen có chỗ cho 2. Những nguyên tử lớn hơn như lưu huỳnh và phosphorus (photpho) có thể có nhiều hơn quanh mình trong hình vẽ. Trong tập này bạn ít gặp chúng.

@fig:psh-account là sổ thu chi của một giai đoạn, từng dòng một. Một ion hydroxide cho nguyên tử carbon của chloromethane một cặp electron, và ion chloride ra đi với cặp cũ.

::: figure fig:psh-account {fig=o1-04-account-book width=1}
Sổ thu chi của một giai đoạn. Đếm con số 8 quanh một nguyên tử bằng cách tính cả hai electron của mỗi vạch. Đếm con số 22 bằng cách tính mỗi vạch một lần.
:::

Hãy xem các con số được tính thế nào, vì có hai cách đếm và chúng trả lời hai câu hỏi. "Chỗ này đầy đến đâu?" Với câu này, bạn tính cho nguyên tử cả hai electron của mỗi vạch. Carbon có bốn vạch, nên quanh nó có 8 electron. "Tất cả có bao nhiêu?" Với câu này, bạn đếm mỗi cặp một lần. Ion hydroxide mang đến 8 electron, và chloromethane mang đến $4 + 3 + 7 = 14$. Vậy trước đó có 22. Sau đó, methanol có 14 và ion chloride có 8, và lại là 22.

Các điện tích kể cùng câu chuyện ấy bằng những số nhỏ. Dấu trừ trước ở oxygen, bây giờ ở chlorine. Trong lúc ấy, một cặp đã vào và một cặp khác đã ra. Carbon trước là 0 và sau là 0, dù nó ở giữa mọi chuyện.

## Carbon từ chối vạch thứ năm {#sec:psh-fifth}

Bây giờ hãy vẽ cùng giai đoạn ấy mà thiếu một mũi tên. Ion hydroxide cho carbon cặp electron của mình, và không có gì khác xảy ra. Bạn được gì?

::: example ex:psh-five-bonds
**Thiếu một mũi tên.** *Vẽ sản phẩm của mũi tên thứ nhất trong @fig:psh-five-bonds rồi đếm.*

*Lời giải.* Mũi tên tạo ra một vạch từ oxygen đến carbon. Không mũi tên nào lấy vạch nào đi, nên cả bốn vạch cũ ở lại. Carbon có năm vạch, tức là $5 \times 2 = 10$ electron. Chỉ có chỗ cho 8. Mũi tên bị bác.

*Sửa lại.* Một cặp cũ phải rời carbon trong cùng giai đoạn. Có hai loại vạch cũ, ba vạch đến hydrogen và một vạch đến chlorine. Ở chlorine, cặp electron có một ngôi nhà tốt, vì ion chloride là base của một acid mạnh. Một nguyên tử hydrogen ra đi cùng một cặp electron thì là ion $\ce{H-}$, một trong những base mạnh nhất có được. Vậy vạch ra đi là vạch đến chlorine. Mũi tên thứ hai bắt đầu ở vạch C-Cl và kết thúc ở chlorine. Bây giờ carbon có bốn vạch, như trong @fig:psh-two-arrows.

*Kiểm tra.* Tổng điện tích trước là −1, sau cũng là −1. Trong hình bị bác, tổng điện tích cũng đúng! Oxygen đi từ −1 lên 0, và carbon từ 0 xuống −1. Chỉ hai tổng thôi thì không tìm ra lỗi này. Bạn cần cả giới hạn nữa.
:::

::: figure fig:psh-five-bonds {fig=o1-04-five-bonds-refused width=1}
Một mũi tên, và cái mà nó sẽ cho. Vòng tròn đánh dấu nguyên tử không còn chỗ.
:::

::: figure fig:psh-two-arrows {fig=o1-04-two-arrows-make-peace width=1}
Cũng hai hạt ấy với cả hai mũi tên. Carbon trước thì đầy và sau cũng đầy.
:::

Điều này đáng có một quy tắc riêng, vì bạn sẽ dùng nó ở gần như mọi trang của tập này.

::: model mod:psh-octet-of-carbon (Một vào, một ra) {lean="none: một quy tắc để vẽ; phép đếm cho một giai đoạn cụ thể do chương trình kiểm tra làm"}
Nguyên tử carbon có bốn vạch thì đầy. Một vạch mới đến nó cần một vạch cũ ra đi trong cùng giai đoạn. Nguyên tử carbon chỉ có ba vạch và một dấu cộng thì chưa đầy, và ở đó một mũi tên là đủ.
:::

"Một vạch cũ" cũng có thể là vạch thứ hai của một liên kết đôi. Nếu một cặp electron đến nguyên tử carbon của C=O, vạch thứ hai có thể chuyển lên oxygen. Không nguyên tử nào rời phân tử, thế mà cuối cùng carbon vẫn có bốn vạch. Một phần lớn của Tập O2 xây trên riêng giai đoạn này.

## Hydrogen chỉ giữ được hai {#sec:psh-two-only}

Nguyên tử hydrogen là cửa hàng nhỏ nhất phố. Nó có một vạch, và thế là đầy. Vì vậy mỗi proton chuyển chủ đều cần hai mũi tên, một mũi tên mang cặp mới đến và một mũi tên lấy cặp cũ đi. @fig:psh-hydrogen-two cho thấy cùng một cặp hạt hai lần.

::: figure fig:psh-hydrogen-two {fig=o1-04-hydrogen-can-only-hold-two width=1}
Một ion hydroxide lấy proton của một ion oxonium. Ở bên trái thiếu mũi tên thứ hai, và nguyên tử hydrogen sẽ có 4 electron.
:::

Đây là chỗ thiếu hay gặp nhất trong hình vẽ của người mới học, và có lí do. Mũi tên bị thiếu không dính gì đến liên kết mới, mà mắt thì đang nhìn liên kết mới. Vậy hãy tập thành thói quen. Khi vừa vẽ một mũi tên đến một nguyên tử hydrogen, hãy hỏi ngay: *thế cặp cũ của nó đi đâu?*

## Không được nhảy {#sec:psh-jumps}

Cách thứ ba để làm hỏng cuốn sổ là một mũi tên dài. Bên trái của @fig:psh-long-arrow có hai mũi tên trong ion của ethenol. Mũi tên thứ nhất chuyển một cặp electron từ oxygen vào vạch bên cạnh. Mũi tên thứ hai chuyển vạch thứ hai của C=C đến nguyên tử carbon cuối cùng. Cặp nào cũng ở lại trong xóm của mình.

::: figure fig:psh-long-arrow {fig=o1-04-long-arrow-refused width=1}
Hai mũi tên ngắn, và một mũi tên dài nhảy qua một nguyên tử.
:::

Bên phải, một mũi tên nhảy từ oxygen qua nguyên tử ở giữa đến nguyên tử carbon cuối cùng. Đọc như một mệnh lệnh thì nó nói: vẽ một vạch từ oxygen đến nguyên tử carbon cuối cùng. Như vậy sẽ có một vòng ba nguyên tử. Nhưng nguyên tử carbon cuối cùng đã có đủ bốn vạch, hai đến hydrogen và hai đến láng giềng, nên nó sẽ có 10 electron.

Bây giờ hãy so hai kết quả trên giấy. Bạn sinh viên vẽ mũi tên dài muốn nói một điều có thật. Điện tích *đúng là* xuất hiện ở nguyên tử carbon cuối cùng. Bạn ấy vẽ nơi điện tích đi đến. Mũi tên cong thì cho biết một cặp electron đi đến đâu, mà không cặp nào đi hết quãng đường ấy. Hai cặp, mỗi cặp chuyển một chỗ, và dấu trừ hiện ra ở đầu xa. Giống như một hàng người ngồi trên ghế dài. Một người ngồi xuống ở đầu bên trái, ai cũng dịch đi một chỗ, và ở đầu bên phải có người phải đứng lên. Không ai chạy dọc theo chiếc ghế cả.

## Bác một mũi tên như thế nào {#sec:psh-refuse}

Bây giờ bạn có thể nói "không" với một hình vẽ, và nêu một lí do mà người khác kiểm tra được. Hãy hỏi ba câu này, theo đúng thứ tự.

1. **Có nguyên tử nào vượt giới hạn không?** Trước hết hãy nhìn những nguyên tử ở cuối các mũi tên.
2. **Số electron có bằng nhau không?** Đếm mỗi cặp một lần, trước và sau.
3. **Tổng điện tích có bằng nhau không?** Việc này mất hai giây, và nó bắt được phần lớn những dấu bị quên.

Trước câu thứ nhất còn phải nhìn chính mũi tên, như ở @sec:psh-grammar: ở đuôi có cặp electron nào không, và ở đầu có chỗ nhận không? @fig:psh-eight-refused có tám hình để bạn tập, và không hình nào đúng. Ở mỗi hình, hãy dừng lại ở lỗi đầu tiên và nói to lỗi ấy ra. Bốn hình hỏng ngay khi nhìn mũi tên. Hai hình hỏng vì giới hạn, một hình vì số electron, và một hình vì điện tích.

::: figure fig:psh-eight-refused {fig=o1-04-eight-arrows-to-refuse width=1 interactive=wrong-arrow-doctor}
Tám hình vẽ để bác. Ở hình 7 và hình 8, các hạt sau giai đoạn nằm dưới các hạt trước giai đoạn.
:::

Một giai đoạn qua được cả ba câu thì có nghĩa là gì? Chỉ có nghĩa là nó *được phép trên giấy*. Sổ thu chi nói được "không", và nó không bao giờ nói được "có". Chloromethane và một ion chloride cho một cuốn sổ không có lỗi, và methane trao một proton cho nước cũng vậy. Một trong hai việc ấy diễn ra với tốc độ đo được trong phòng thí nghiệm. Việc kia thì bạn sẽ không bao giờ thấy. Để chọn giữa các giai đoạn được phép, bạn cần nhiều hơn phép đếm, và đó là phần tiếp theo.

::: check chk:psh-fault
1. Hãy nhìn @fig:psh-check-fault. Một trong năm hình là đúng. Hình nào?
2. Gọi tên lỗi của từng hình còn lại. Nêu số electron hoặc tổng điện tích cho thấy lỗi ấy.
3. Sửa A, B và D: hãy nói mũi tên sai hoặc thiếu phải đi từ đâu đến đâu.
4. Các hạt trước một giai đoạn có điện tích +1, 0 và −1. Một người bạn tính ra tổng sau giai đoạn là +1. Bạn có cần nhìn các mũi tên mới biết là có chỗ sai không?
5. Một cặp electron có thể đến nguyên tử carbon của $\ce{(CH3)3C+}$ mà không cần mũi tên thứ hai không? Vì sao?
:::

::: figure fig:psh-check-fault {fig=o1-04-check-find-the-fault width=1}
Năm hình cho các câu tự kiểm tra. Bốn hình có lỗi.
:::
