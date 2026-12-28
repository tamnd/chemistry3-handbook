---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/14-crispr/exercises.md
source_hash: 65775bc7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một bộ nhiễm sắc thể của chúng ta có $3{,}055\times10^9$ cặp, và *E. coli* có $4{,}64\times10^6$ cặp. Cứ 16 chỗ thì có một chỗ có GG bên cạnh. Một văn bản hai mươi chữ là một trong $4^{20} = 1{,}1\times10^{12}$ văn bản. Mọi văn bản trong các bài tập đều tự đặt ra. Tất cả đều làm trên giấy.

## Những bước đầu tiên

::: exercise exr:cpr-fold-a-repeat {level=1 kind=context views=true}
::: figure fig:cpr-problem-fold {fig=b3-14-problem-fold-a-repeat width=1}
Một đoạn lặp tự đặt ra và các ô trống của mạch kia.
:::

1. Viết các chữ của mạch dưới.
2. Đọc mạch dưới từ đầu 5′ của chính nó. Bao nhiêu chữ ở phần đầu giống như ở mạch trên?
3. Gập mạch *trên* lại trên chính nó. Những chữ nào ghép đôi với nhau, và những chữ nào ở lại trong vòng?
4. Năm 1987, một enzyme dừng lại ở một chỗ như thế. Hãy nói mỗi ý bằng một câu: người đọc khối gel thấy gì, phân tử làm gì, và tờ giấy với các chữ cho thấy gì.
:::

::: exercise exr:cpr-sixteen-letters {level=1 kind=computation}
Giả sử một RNA dẫn đường chỉ có 16 chữ, với GG bên cạnh chỗ của nó.

1. Văn bản của nó đứng do ngẫu nhiên ở bao nhiêu chỗ trong bộ gen của chúng ta, không sai chữ nào?
2. Có bao nhiêu văn bản sai nhiều nhất một chữ?
3. Bạn dự kiến gặp chúng ở bao nhiêu chỗ?
4. Theo cùng cách ước lượng, phage lambda có 6063 chỗ có GG. Câu trả lời cho câu 3 với lambda là bao nhiêu?
5. Người gác này đủ tốt cho ngôi nhà nào trong hai ngôi nhà?
:::

::: exercise exr:cpr-one-three-seven {level=1 kind=context}
Hãy viết HAI BÀN TAY XIN MỘT QUẢ CAM liền nhau, không có khoảng trống. Có một vết cắt ở phía sau chữ thứ tư. Khi hai đầu được nối, một số chữ ở *phía sau* vết cắt bị thiếu.

1. Bỏ đi một chữ, rồi viết phần còn lại thành những từ ba chữ.
2. Làm lại với ba chữ bị thiếu, rồi với bảy chữ.
3. Trong trường hợp nào bạn đọc được phần cuối của câu?
4. Hãy so phần cuối của các văn bản thiếu một chữ và thiếu bảy chữ. Bạn nhận ra điều gì, và vì sao lại thế?
5. Từ 1 đến 12 chữ, mất bao nhiêu chữ thì khung còn đúng?
:::

::: exercise exr:cpr-which-way-round {level=1 kind=context views=true}
::: figure fig:cpr-problem-which {fig=b3-14-problem-which-way-round width=1}
Ba hình vẽ một RNA dẫn đường ở cùng một DNA đã mở. Hai chữ cố định màu cam.
:::

1. Trong hình nào thì RNA dẫn đường nằm đúng như Cas9 cần?
2. Trong một hình, RNA dẫn đường hoàn toàn không ghép đôi. Đó là hình nào, và *hai* điều nào sai ở đó?
3. Trong một hình, cả tám chữ đều ghép đôi, mà protein vẫn sẽ không cắt ở đó. Thiếu cái gì?
4. Vì sao RNA dẫn đường phải chạy ngược chiều với mạch mà nó ghép đôi?
:::

## Hai ý cùng một lúc

::: exercise exr:cpr-small-house {level=2 kind=computation}
Một RNA dẫn đường có hai mươi chữ. Chúng ta nhìn vào bộ gen của *E. coli*.

1. Có bao nhiêu chỗ có GG trên cả hai mạch?
2. Bạn dự kiến bao nhiêu chỗ cho một văn bản sai nhiều nhất một chữ? Hãy dùng @eq:cpr-near-matches.
3. Còn sai nhiều nhất ba chữ thì sao?
4. Phải lấy bao nhiêu RNA dẫn đường do bốc thăm thì bạn mới dự kiến có một chỗ như ở câu 3?
5. Vì sao cùng một protein lại an toàn hơn trong một vi khuẩn so với trong chúng ta, tuy ở đó nó không nghiêm khắc hơn?
:::

::: exercise exr:cpr-three-lists {level=2 kind=context}
::: figure fig:cpr-problem-lists {fig=b3-14-problem-three-lists width=1}
Danh sách của ba tế bào thuộc cùng một loại vi khuẩn. Chữ giống nhau nghĩa là đoạn giống nhau. Các đoạn mới đi vào ở bên trái. Tự đặt ra.
:::

1. Đoạn nào cũ nhất trong cả ba danh sách?
2. Hai tế bào nào có chung tế bào mẹ lâu nhất? Bạn thấy điều đó bằng cách nào?
3. Tế bào Z có d và e ở chỗ mà các tế bào kia có b và c. Hãy kể một câu chuyện giải thích điều này.
4. Cách giải thích nào trong ba cách ở @sec:cpr-three-explanations dự đoán được một bức tranh như thế? Hai cách kia sẽ dự đoán gì về các đoạn?
5. Một tế bào thứ tư có danh sách h, b, a. Hãy kể hai câu chuyện cho nó.
:::

::: exercise exr:cpr-a-fault-in-the-list {level=2 kind=context views=true}
::: figure fig:cpr-problem-fault {fig=b3-14-problem-a-fault-in-the-list width=1}
Một danh sách trong đó có một đoạn lặp không giống các đoạn khác.
:::

Do một trục trặc, một đoạn lặp của danh sách đã nhận hai chữ khác. Người gác của tế bào này tìm một chữ bất kì rồi đến GG.

1. Đoạn nào của danh sách giờ có thể bị cắt bởi chính RNA dẫn đường của nó?
2. Vì sao hai đoạn còn lại vẫn an toàn?
3. Vết cắt nằm ở đâu?
4. Hãy kể theo ba cách nhìn: điều gì xảy ra với tế bào, điều gì xảy ra ở phân tử, và trên giấy có gì đã thay đổi?
5. Hầu như chúng ta không bao giờ tìm thấy tế bào có lỗi như thế. Điều này có chứng tỏ rằng lỗi ấy không bao giờ xảy ra không?
:::

::: exercise exr:cpr-hundred-repairs {level=2 kind=data}
::: figure fig:cpr-problem-hundred {fig=b3-14-problem-hundred-repairs width=1}
Một trăm văn bản sau một vết cắt và việc nối, xếp theo số chữ được thêm vào hoặc bị mất. Không đếm những văn bản không thay đổi. Các con số tự đặt ra.
:::

1. Trong một trăm văn bản, bao nhiêu văn bản giữ được khung?
2. Bây giờ chỉ nhìn các trường hợp mất chữ. Bao nhiêu phần trong đó giữ được khung? Hãy so với một trong ba.
3. Cột nào góp nhiều nhất vào sự khác nhau giữa câu trả lời cho câu 1 và câu 2?
4. Cột ở −7 cao hơn các cột bên cạnh. Hãy nêu một lí do liên quan đến văn bản ở vết cắt.
5. Từ hình này, bạn có nói được bao nhiêu vết cắt đã được vá mà không có thay đổi không?
6. Mẫu này được đọc với một cửa sổ 100 chữ. Ở đây thiếu những thay đổi nào?
:::

::: exercise exr:cpr-books-of-bonds {level=2 kind=computation}
Chúng ta chỉ đếm các liên kết từ phosphorus đến oxygen trong hai mạch của DNA. Trong tế bào của chúng ta, một ligase tách một ATP cho mỗi liên kết mà nó tạo ra.

1. Cas9 cắt đứt bao nhiêu liên kết, và nó dùng bao nhiêu phân tử nước?
2. Hai đầu được nối ngay, không mất gì. Có bao nhiêu liên kết được tạo ra, và bao nhiêu ATP bị tách?
3. Trước khi nối, ba chữ bị gỡ khỏi một đầu, ở cả hai mạch, từng chữ một. Thêm bao nhiêu liên kết bị cắt đứt?
4. Sổ sách của câu 2 nói gì khi tế bào đã cắt rồi khép cùng một chỗ năm lần?
5. Cas9 là một enzyme, và nó không thay đổi hướng nào là hướng xuống dốc. Vậy sức đẩy cho nhát cắt từ đâu đến?
:::

::: exercise exr:cpr-both-copies {level=2 kind=computation}
Một tế bào có hai bản của một gen. Trong một phép thử, 90 trong 100 bản bị thay đổi ở vết cắt, và cứ bốn bản bị thay đổi thì có một bản giữ được khung.

1. Bao nhiêu phần của tất cả các bản có khung sai?
2. Giả sử hai bản của một tế bào không biết gì về nhau. Bao nhiêu phần số tế bào có khung sai ở cả hai bản, ở một bản, và không ở bản nào?
3. Ba phần ấy có cộng lại thành một không?
4. Có người báo cáo: "Trong 68 phần trăm, gen đã hỏng." 68 phần trăm này là của cái gì? Người đọc sẽ nghĩ gì?
5. Trong một mẫu thật, số tế bào có cả hai bản không thay đổi nhiều hơn số bạn đã tính. Lí do có thể là gì?
:::

::: exercise exr:cpr-eight-sentences {level=2 kind=context}
Hãy xếp các câu này: sự kiện, giá trị, hay hỗn hợp. Một câu về sự kiện cũng có thể là câu sai. Hãy tháo một trong các câu hỗn hợp ra.

1. Trong 61 bản tuyên bố, 40 bản nói rằng bây giờ không nên cho phép những thay đổi trong dòng mầm.
2. Vậy không nên cho phép việc đó.
3. Cas9 cần ATP cho nhát cắt.
4. Không thể hỏi một người chưa sinh ra.
5. Do đó cha mẹ được quyết định.
6. Cách chữa trị này quá đắt.
7. Một nửa số vết cắt ở chỗ này được vá sau bốn giờ.
8. Phương pháp này đủ chính xác cho một thử nghiệm trên người.
:::

## Cho một buổi tối dài

::: exercise exr:cpr-count-the-near-ones {level=3 kind=derivation}
Chúng ta làm tiếp với tổng trong @eq:cpr-near-matches.

1. Hãy chứng tỏ rằng số văn bản có đúng $i+1$ chữ sai bằng $3(k-i)/(i+1)$ lần số văn bản có đúng $i$ chữ sai.
2. Với $k = 20$, hãy tính hệ số này cho $i = 0$, 1, 2 và 3. Bạn có được các số văn bản của @ex:cpr-near-matches không?
3. Với $i$ nào thì hệ số xuống dưới 1? Điều đó nghĩa là gì?
4. Hãy chứng tỏ rằng tổng theo *mọi* $i$ từ 0 đến $k$ là $4^k$. Bạn có cần một phép tính cho việc này không?
5. Bây giờ là một protein chỉ nghiêm khắc ở gần GG. Mười hai chữ cạnh GG phải khớp, còn tám chữ kia không quan trọng. Bạn dự kiến bao nhiêu chỗ trong bộ gen của chúng ta? Con số này nằm giữa hai hàng nào của bảng?
:::

::: exercise exr:cpr-how-long-to-search {level=3 kind=estimation}
Giả sử một lần ghé vào một chỗ có GG mất một phần nghìn giây, và việc đi lại giữa các lần ghé không mất thời gian. Cả hai con số đều tự đặt ra cho bài này.

1. Một protein cần bao lâu cho số lần ghé bằng số chỗ có GG trong bộ gen của chúng ta?
2. Còn trong *E. coli*?
3. Protein không đi theo thứ tự. Nó đến mỗi chỗ do ngẫu nhiên. Sau số lần ghé bằng số chỗ, xác suất để chỗ đúng nằm trong số đó là bao nhiêu?
4. Bao nhiêu protein phải tìm cùng một lúc, nếu trong tế bào của chúng ta việc này phải mất khoảng một giờ?
5. Lần ghé nào không được gì là uổng phí. Nếu protein hỏi *bốn* chữ cố định thì việc tìm có nhanh hơn không? Vi khuẩn sẽ phải trả giá gì cho điều đó?
:::

::: exercise exr:cpr-the-price-of-strictness {level=3 kind=estimation}
Hai protein tự đặt ra cắt cùng một DNA trong một giờ. DNA này có một chỗ đúng và mười chỗ gần như khớp.

| Protein | Chỗ đúng bị cắt | Mỗi chỗ sai bị cắt |
| --- | ---: | ---: |
| M, loại dễ dãi | 90 trong 100 | 2 trong 100 |
| S, loại nghiêm khắc | 60 trong 100 | 2 trong 10 000 |

Các chỗ không biết gì về nhau.

1. Trong bao nhiêu phần số tế bào không có chỗ sai nào bị cắt, với M và với S?
2. Trong bao nhiêu phần thì chỗ đúng bị cắt và không chỗ sai nào bị cắt?
3. Protein nào tốt hơn?
4. Hãy cho một tế bào một điểm nếu cắt đúng, và trừ $w$ điểm nếu có bất kì nhát cắt sai nào. Với $w$ nào thì M và S có cùng giá trị trung bình?
5. Ai có thể nói cho bạn biết $w$ nên lớn bao nhiêu?
6. Protein nào không bao giờ cắt ở một chỗ sai?
:::

::: exercise exr:cpr-what-would-change-your-mind {level=3 kind=context}
Hãy chọn một câu hỏi của @sec:cpr-fact-or-value hoặc @sec:cpr-positions mà bạn có ý kiến. Viết nửa trang, và nếu bạn muốn thì đừng cho ai xem.

1. Viết ý kiến của bạn bằng một câu.
2. Tách nó thành các sự kiện và các giá trị trong đó.
3. Với mỗi sự kiện: bạn phải đọc hay đo được điều gì thì mới bỏ nó?
4. Với giá trị: bạn đã nghe lí do của ai, và chưa nghe của ai?
5. Viết lí do hay nhất *chống lại* ý kiến của bạn, sao cho một người giữ lí do ấy sẽ nói "đúng, ý tôi là thế".
:::
