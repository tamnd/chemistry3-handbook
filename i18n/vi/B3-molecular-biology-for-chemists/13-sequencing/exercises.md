---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/13-sequencing/exercises.md
source_hash: b34ec10b
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi đường ghi, cái thang và cái máy không có nguồn đều tự đặt ra cho trang này. Văn bản người có $3{,}055 \times 10^9$ chữ. Khi không nói gì khác, các đoạn đọc rơi vào những chỗ ngẫu nhiên.

## Những bước đầu tiên

::: exercise exr:sqc-read-a-ladder {level=1 kind=context views=true}
@fig:sqc-problem-ladder cho thấy một cái thang có mười nấc.

1. Đọc văn bản của mạch mới và viết hai đầu của nó bên cạnh.
2. Viết văn bản của khuôn ở chỗ này, từ 5′ đến 3′.
3. Chuỗi dài nhất nằm trong làn nào, và chữ cuối cùng của nó là gì?
4. Hãy vẽ chữ cuối cùng ấy như một phân tử bằng lời: nguyên tử nào đứng ở carbon 3′, và từ đó suy ra điều gì?
:::

::: figure fig:sqc-problem-ladder {fig=b3-13-problem-ladder width=1}
Một cái thang cho hai bài tập. Các chuỗi ngắn nằm ở phía dưới.
:::

::: exercise exr:sqc-three-times-over {level=1 kind=computation}
Bạn đọc văn bản người đến độ phủ 3 với các đoạn đọc 150 chữ.

1. Đó là bao nhiêu đoạn đọc?
2. Bao nhiêu phần của văn bản chưa đoạn đọc nào gặp, và đó là bao nhiêu chữ?
3. Bạn đọc thêm chừng ấy nữa. Còn bao nhiêu chữ chưa đọc?
4. Tỉ lệ chưa đọc đã giảm bao nhiêu lần? Hãy nói bằng một câu vì sao hệ số này như nhau cho mỗi lần thêm 3 vào độ phủ.
:::

::: exercise exr:sqc-hundred-letters {level=1 kind=computation}
Một đoạn đọc có 100 chữ, và tất cả đều có chất lượng Q20.

1. Trung bình có bao nhiêu lỗi trong đó?
2. Bao nhiêu phần các đoạn đọc như thế hoàn toàn không có lỗi?
3. Trả lời cả hai câu hỏi cho Q30.
4. Mỗi chữ cần chất lượng bao nhiêu để một nửa số đoạn đọc 100 chữ không có lỗi?
:::

::: exercise exr:sqc-read-from-above {level=1 kind=context views=true}
Một sinh viên đọc cái thang của @fig:sqc-problem-ladder từ trên xuống dưới và viết 5′-ACCAGATTCG-3′.

1. Các chữ có đúng không? Thứ tự có đúng không? Hai đầu có đúng không?
2. Hãy đổi càng ít kí hiệu càng tốt để được một dòng đúng.
3. Một sinh viên khác nói: "Không sao cả, vì đó là văn bản của mạch kia." Hãy kiểm tra điều này với ba chữ đầu tiên.
4. Trong hình của một cái thang, làm sao bạn thấy đầu 5′ ở đâu?
:::

## Hai ý cùng một lúc

::: exercise exr:sqc-e-coli {level=2 kind=computation}
Bộ gen của *E. coli* có 4 639 221 cặp [@blattner1997].

1. Độ phủ nào để lại chưa đến 100 chữ chưa đọc?
2. Đó là bao nhiêu đoạn đọc 150 chữ?
3. Tính số chữ chưa đọc cho các độ phủ 10 và 11.
4. Độ phủ nào để lại chưa đến một chữ chưa đọc? Vì sao khi đó vẫn không ai hứa rằng văn bản đã đầy đủ?
:::

::: exercise exr:sqc-vote-of-seven {level=2 kind=computation}
Bảy đoạn đọc nằm trên một chữ. Hãy lấy chữ mà ít nhất bốn đoạn trong đó đưa ra. Các lỗi rơi ngẫu nhiên.

1. Cuộc bỏ phiếu sai với xác suất bao nhiêu khi một đoạn đọc sai trong 5 phần trăm số chữ của nó?
2. Với 1 phần trăm thì bao nhiêu, và với 10 phần trăm?
3. Trong ba trường hợp ấy, còn lại bao nhiêu chữ sai trong 1431 chữ của gen insulin?
4. Ở một chỗ của văn bản, cả bảy đoạn đọc có cùng một điểm yếu. Phép tính sai ở đâu tại chỗ ấy?
:::

::: exercise exr:sqc-two-peaks {level=2 kind=data}
@fig:sqc-problem-two-peaks cho thấy đường ghi của một đoạn từ DNA của một người, làm bằng cái thang bốn màu. Các con số là chiều cao của các đỉnh ở các chỗ từ 6 đến 10, cho màu cao nhất và cho màu thứ hai.

| Chỗ | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cao nhất | T 98 | C 101 | A 52 | G 97 | T 95 |
| Thứ hai | C 3 | A 2 | G 49 | T 4 | G 2 |

1. Ở đâu có hai đỉnh đứng cùng một chỗ? Cộng lại chúng cao bao nhiêu, so với một đỉnh bình thường?
2. Một người có hai bản của đoạn này, một từ mẹ và một từ cha. Hãy dùng điều đó để giải thích đường ghi.
3. Bây giờ có 30 đoạn đọc từ các chấm nằm trên chỗ này. Trung bình có bao nhiêu chữ A? Xác suất để cả 30 đoạn có cùng một chữ là bao nhiêu?
4. Đường ghi sẽ trông ra sao sau chỗ 8, nếu một trong hai bản có thêm một chữ ở đó?
:::

::: figure fig:sqc-problem-two-peaks {fig=b3-13-problem-two-peaks width=1}
Một đường ghi có điều gì đó lạ. Tính cho trang này.
:::

::: exercise exr:sqc-ten-in-a-pore {level=2 kind=computation}
Một mạch đi qua một cái lỗ với 450 chữ mỗi giây. Thiết bị ghi 4000 số đọc mỗi giây.

1. Một dãy mười chữ giống nhau kéo dài bao lâu, và đó là bao nhiêu số đọc?
2. Trong một đoạn đọc, mạch đi chậm hơn 10 phần trăm; trong một đoạn khác, nhanh hơn 10 phần trăm. Một chương trình chỉ biết tốc độ thường gặp sẽ đếm được bao nhiêu chữ trong mỗi đoạn?
3. Đến độ dài nào của dãy thì sai lệch 10 phần trăm còn nhỏ hơn nửa chữ?
4. 20 000 số đọc mỗi giây có giúp được không?
:::

::: exercise exr:sqc-two-thousand-pores {level=2 kind=computation}
Một tấm có 2000 cái lỗ, và mỗi lỗ đọc 450 chữ mỗi giây không nghỉ.

1. Mất bao lâu để đọc số chữ bằng số chữ của văn bản người?
2. Mất bao lâu cho độ phủ 30?
3. Một tấm kính có một tỉ chấm cần năm phút cho mỗi lượt và làm 150 lượt. Trung bình nó cho bao nhiêu chữ mỗi giây? Tấm nào nhanh hơn?
4. Hãy nêu một điều mà tấm chậm hơn làm được còn tấm nhanh hơn thì không.
:::

::: exercise exr:sqc-close-the-gap {level=2 kind=context views=true}
Trong một văn bản, đoạn R xuất hiện ba lần. Nó dài 500 chữ. Mọi hàng đã ghép xong, và còn lại hai thứ tự:

A R B R C R D và A R C R B R D

@fig:sqc-problem-gap cho thấy bốn đoạn đọc mới. Chúng dài 150, 400, 700 và 2000 chữ.

1. Mỗi đoạn trong bốn đoạn đọc nằm ở đâu, và nó nói gì về thứ tự?
2. Những đoạn đọc nào quyết định?
3. Có người đề nghị cho bạn thêm độ phủ 30, bằng các đoạn đọc 150 chữ. Bao nhiêu đoạn trong đó nằm trọn bên trong một trong ba đoạn R? Bạn biết thêm điều gì từ chúng?
4. B, C và D bắt đầu bằng ba chữ khác nhau. Một đoạn đọc phải dài ít nhất bao nhiêu để quyết định được?
:::

::: figure fig:sqc-problem-gap {fig=b3-13-problem-a-gap width=1}
Hai thứ tự, và bốn đoạn đọc được đặt bên dưới thứ tự thứ nhất.
:::

::: exercise exr:sqc-rare-or-always {level=2 kind=context}
Trong cái thang, cứ vài trăm chữ thì có một chữ chặn. Trên tấm kính có các chấm, chữ nào cũng là chữ chặn.

1. Một cái thang sẽ cho thấy gì nếu chữ nào cũng là chữ chặn?
2. Một chấm sẽ cho thấy gì nếu chỉ một trong 500 chữ là chữ chặn, còn lại là chữ thường?
3. Loại chữ chặn nào trong hai loại phải gỡ ra được, và vì sao?
4. Cả hai phương pháp dùng cùng một bước của enzyme. Phương pháp nào nhìn xem một chuỗi dừng *khi nào*, và phương pháp nào nhìn xem nó dừng *ở đâu*?
:::

## Cho một buổi tối dài

::: exercise exr:sqc-derive-unread {level=3 kind=derivation}
Hãy suy ra tỉ lệ các chữ mà không đoạn đọc nào gặp.

1. Một văn bản là một vòng $L$ chữ. Một đoạn đọc $l$ chữ bắt đầu ở một chỗ ngẫu nhiên. Hãy chỉ ra rằng nó bỏ lỡ một chữ cho trước với xác suất $1 - l/L$.
2. $N$ đoạn đọc không biết gì về nhau. Hãy viết xác suất để tất cả đều bỏ lỡ chữ ấy, và dùng $\ln(1 - x) \approx -x$ khi $x$ nhỏ.
3. Hãy khai triển thêm một bước, với $\ln(1 - x) \approx -x - x^2/2$. $\mathrm{e}^{-c}$ sai bao nhiêu lần? Hãy đặt vào $l/L = 0{,}2$ và $c = 1$.
4. Trong @fig:sqc-unread, các đoạn đọc thật ở độ phủ 1 nằm dưới đường cong. Hệ số của bạn có đi đúng hướng không?
:::

::: exercise exr:sqc-best-stopper {level=3 kind=derivation}
Bạn muốn đọc chữ thứ $n$ của một cái thang tốt nhất có thể. Một chuỗi dừng ở mỗi chữ với xác suất $p$.

1. Hãy chỉ ra rằng tỉ lệ các chuỗi kết thúc đúng ở chữ thứ $n$ là $p(1 - p)^{n-1}$.
2. Tìm $p$ làm cho tỉ lệ này lớn nhất.
3. Tính tỉ lệ ấy ở chữ thứ 500 cho $p$ = 0,0005, 0,002 và 0,005.
4. Lựa chọn của bạn là tốt nhất cho chữ thứ 500. Khi đó nấc 10 đậm gấp bao nhiêu lần nấc 500? Điều này tốt hay xấu?
:::

::: exercise exr:sqc-number-of-gaps {level=3 kind=estimation}
Bạn đọc văn bản người bằng các đoạn đọc 150 chữ, hoặc bằng các đoạn đọc 10 000 chữ. Hãy dùng @eq:sqc-gaps.

1. Hãy ước lượng số hàng cho cả hai loại ở độ phủ 10.
2. Số chữ chưa đọc như nhau cho cả hai loại. Vì sao số hàng thì không?
3. Có người đọc 5 lần bằng các đoạn đọc dài, và có người đọc 10 lần bằng các đoạn đọc ngắn. Ai có ít hàng hơn?
4. Với các đoạn đọc ngắn và độ phủ 20, ước lượng ấy cho khoảng một hàng. Hãy nói vì sao chưa ai từng có kết quả này.
:::

::: exercise exr:sqc-which-method {level=3 kind=context}
Bạn có ba phương pháp: cái thang bốn màu, tấm kính có các chấm, và cái lỗ. Hãy chọn một hoặc hai cho mỗi trường hợp, và nêu lí do bằng các từ *độ dài*, *lỗi* và *số lượng*.

1. Có người đã chép một đoạn 600 chữ và muốn biết từng chữ trong đó có đúng không.
2. Văn bản của một loài đã biết. Ở một cây khác cùng loài, người ta tìm những chữ lẻ khác đi, trong cả văn bản một tỉ chữ.
3. Chưa ai từng thấy văn bản của một loài dương xỉ hiếm. Nó đầy những đoạn lặp dài từ 5000 đến 15 000 chữ.
4. Với mỗi lựa chọn, hãy nêu loại lỗi mà bạn phải dự kiến, và bạn sẽ làm gì với nó.
:::
