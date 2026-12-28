---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/exercises.md
source_hash: 4f2f6c8a
translator: agent:vi-2026-12
reviewed_by: ""
---

Khi không nói gì khác, cả bốn chữ đều hay gặp như nhau và nối nhau một cách ngẫu nhiên, và một nhát cắt đi qua cả hai mạch. Mọi văn bản, cái thang và bản đồ không ghi nguồn đều được tự đặt ra cho trang này.

## Những bước đầu tiên

::: exercise exr:gtl-ten-thousand {level=1 kind=computation}
*Bao nhiêu lần?* Một sợi DNA có 10 000 cặp.

1. Bạn dự đoán bao nhiêu chỗ cho một từ nhất định có bốn chữ, có năm chữ, có sáu chữ và có tám chữ?
2. Từ sáu chữ có mặt ở đó tại ba chỗ. Enzyme để lại bao nhiêu mảnh? Nếu DNA là một cái vòng thì được bao nhiêu mảnh?
3. Xác suất để một từ sáu chữ nhất định hoàn toàn không có mặt ở đó là bao nhiêu? Hãy dùng $\mathrm{e}^{-N}$.
:::

::: exercise exr:gtl-word-on-both {level=1 kind=context views=true}
Đây là các chữ 105 đến 125 của gen chúng ta, trên mạch có các chữ của lời nhắn [@ensemblinsulin2026].

5′-CCCAGCTCTGCAGCAGGGAGG-3′

1. Hãy viết mạch kia ở bên dưới, với hai đầu của nó.
2. Hãy tìm một từ sáu chữ đọc giống nhau trên cả hai mạch. Nó bắt đầu ở chữ nào của gen?
3. Hãy tìm hai từ *bốn* chữ đọc giống nhau trên cả hai mạch.
4. Bây giờ quay ngược tờ giấy của bạn và tìm lại từ ấy. Vì sao bạn phải tìm thấy nó ở đúng sáu cặp cũ?
:::

::: exercise exr:gtl-which-end {level=1 kind=context views=true}
::: figure fig:gtl-problem-end {fig=b3-11-problem-which-end width=1}
Bốn hình vẽ của một nhát cắt. Vòng tròn rỗng là một nhóm OH, và vòng tròn đặc là một phosphate.
:::

*Đầu nào?* Một enzyme cắt GAATTC sau chữ G, trên cả hai mạch. Bốn học sinh vẽ những gì còn lại.

1. Hình vẽ nào đúng?
2. Mỗi hình còn lại sai ở đâu?
3. Một ligase nhận hai mảnh như mỗi học sinh đã vẽ. Trong trường hợp nào nó có thể làm sợi lành lại?
:::

::: exercise exr:gtl-letters-for-a {level=1 kind=computation}
Chuỗi A của insulin có 21 amino acid và chuỗi B có 30.

1. Một mạch của gen cho chuỗi A cần bao nhiêu chữ, kể cả một từ kết thúc và một từ cho methionine ở phía trước?
2. Các nhà hoá học năm 1978 làm ra những gen dài 77 và 104 cặp, từ 29 mảnh ngắn [@crea1978]. Trung bình một mảnh có bao nhiêu chữ? Hãy đếm cả hai mạch.
3. Mỗi gen còn dư bao nhiêu cặp cho các dấu hiệu ở phía trước và phía sau?
:::

## Hai ý cùng một lúc

::: exercise exr:gtl-none-at-all {level=2 kind=computation}
*Bao nhiêu lần?* Gen của chúng ta có 1431 chữ.

1. Xác suất để một từ sáu chữ nhất định không có mặt trong đó là bao nhiêu?
2. Ba enzyme đọc ba từ khác nhau. Xác suất để ít nhất một enzyme cắt gen này là bao nhiêu?
3. Có 64 từ sáu chữ đọc giống nhau trên cả hai mạch. Bao nhiêu từ trong số đó phải vắng mặt trong gen? Chúng tôi đếm được 52 từ vắng mặt.
4. Hãy nêu một lí do vì sao 52 nhiều hơn số bạn tìm được.
:::

::: exercise exr:gtl-what-was-cut {level=2 kind=data views=true}
::: figure fig:gtl-problem-ladder {fig=b3-11-problem-what-was-cut width=1}
Bên trái: các mảnh của một sợi sau khi cắt bằng enzyme P, bằng enzyme Q, và bằng cả hai. Bên phải: ba bản đồ của sợi ấy.
:::

Một sợi 5000 cặp có một chỗ cho P và một chỗ cho Q.

1. Hãy đọc độ dài các mảnh từ cái thang. Ở mỗi làn, tổng của chúng có bằng 5000 không?
2. Ở một làn thì có vẻ không bằng. Vạch đậm hơn cho bạn biết gì?
3. Những bản đồ nào trong ba bản đồ là khớp?
4. Có hai bản đồ khớp. Hai bản đồ này có gì chung, và loại phép đo nào có thể quyết định?
:::

::: exercise exr:gtl-rare-letters {level=2 kind=computation}
Trong DNA của một số sinh vật, G và C là hiếm. Hãy lấy một văn bản có 30 phần trăm A, 30 phần trăm T, 20 phần trăm G và 20 phần trăm C, dài một triệu cặp.

1. Bạn dự đoán bao nhiêu chỗ cho GAATTC? Hãy so với trường hợp các chữ hay gặp như nhau.
2. Cũng câu hỏi ấy cho CCCGGG, và cho từ GCGGCCGC có tám chữ.
3. Tỉ lệ nào của A và T gộp lại làm GAATTC hay gặp nhất? Hãy viết xác suất là $(x/2)^4\,((1-x)/2)^2$ và thử $x$ = 0,5; 0,6; 0,67; 0,7 và 0,8.
4. Có người muốn những mảnh dài của một văn bản như thế. Bạn sẽ tìm loại từ nào?
:::

::: exercise exr:gtl-foreign-seam {level=2 kind=context views=true}
Một enzyme cắt GAATTC sau chữ G, và một enzyme khác cắt CAATTG sau chữ C.

1. Hãy vẽ mảnh bên phải của nhát cắt thứ nhất và mảnh bên trái của nhát cắt thứ hai. Chúng có khớp nhau không?
2. Một ligase khép chúng lại. Hãy viết sáu cặp của mối nối. Enzyme nào trong hai enzyme cắt được nó?
3. Hai enzyme khác cắt GGATCC và AGATCT, mỗi enzyme cắt sau chữ đầu tiên. Các chữ tự do của chúng là gì, và mối nối trộn đọc là gì?
4. Một enzyme thứ ba đọc bốn chữ GATC. Nó có cắt được mối nối này không?
5. Các mảnh từ cả hai nhát cắt của câu 1 bơi trong một cái cốc, và mọi đầu đều hay gặp như nhau. Có những loại mối nối nào ra, và enzyme thứ nhất mở được bao nhiêu phần trong số đó?
:::

::: exercise exr:gtl-six-atoms {level=2 kind=computation}
Insulin có sáu cysteine, hai ở chuỗi B và bốn ở chuỗi A.

1. Sáu nguyên tử lưu huỳnh có thể làm thành ba cặp theo bao nhiêu cách?
2. Trong bao nhiêu cách ấy thì hai chuỗi hoàn toàn không được nối với nhau?
3. Mọi cách ghép đều có xác suất như nhau. Bao nhiêu phần các phân tử là đúng?
4. Một protein có tám cysteine. Bây giờ có bao nhiêu cách? Hãy tìm quy tắc.
5. Trong cái cốc của năm 1978, các cây cầu có thể mở và khép nhiều lần. Vì sao điều này tốt hơn một lần khép vĩnh viễn?
:::

::: exercise exr:gtl-why-a-message {level=2 kind=context}
Có ba lối để có được một văn bản cho một protein của người: cắt gen ra khỏi DNA của người, chép lời nhắn hoàn chỉnh của một tế bào thành DNA, hoặc viết một văn bản bằng bảng mã.

1. Lối nào trong ba lối cho một văn bản có intron, và vi khuẩn làm gì với nó?
2. Hãy lấy insulin. Bạn sẽ lấy lời nhắn từ những tế bào nào, và vì sao không lấy từ da?
3. Phải biết điều gì trước khi có thể viết văn bản?
4. Một protein có 1500 amino acid, và không ai biết thứ tự của chúng. Còn lại lối nào?
5. Văn bản nào trong ba văn bản cho bạn biết điều gì đó về các dấu hiệu ở phía trước gen?
:::

::: exercise exr:gtl-six-questions {level=2 kind=context}
Đây là sáu câu hỏi mà người ta có thể đã đặt ra vào năm 1975.

(a) Một cái vòng DNA mới có còn sao chép được sau một tuần ở ngoài tế bào không?

(b) Một rủi ro mà không ai đo được có phải là lí do để hoãn lại không?

(c) Các đầu của DNA người và của DNA vi khuẩn có khớp nhau không?

(d) Ai nên quyết định thí nghiệm nào được làm?

(e) Một *E. coli* đã bị thay đổi có sống được trong ruột người bên cạnh những con khác không?

(f) Cần bao nhiêu năng lượng để làm đứt một liên kết của khung chuỗi?

1. Hãy xếp chúng thành ba nhóm: hoá học đã có câu trả lời, một thí nghiệm có thể trả lời, hoặc không thí nghiệm nào trả lời được.
2. Hãy lấy một câu của nhóm thứ ba. Hoá học vẫn có thể góp gì cho nó?
3. Khoảng 140 người đã gặp nhau, và đa số chính họ làm loại nghiên cứu ấy. Theo bạn, ai đã vắng mặt? Hãy nêu một lí do ủng hộ sự có mặt của họ và một lí do phản đối.
:::

## Cho một buổi tối dài

::: exercise exr:gtl-mean-length {level=3 kind=derivation}
Một từ có $k$ chữ bắt đầu ở mỗi chỗ của một văn bản dài với xác suất $p = 1/4^k$. Hãy coi các chỗ là độc lập với nhau.

1. Hãy chỉ ra rằng một mảnh có đúng $m$ chữ với xác suất $p\,(1 - p)^{m-1}$.
2. Hãy suy ra độ dài trung bình của một mảnh.
3. Hãy chỉ ra rằng với $p$ nhỏ, tỉ lệ các mảnh dài hơn $L$ là $\mathrm{e}^{-pL}$. Bao nhiêu phần các mảnh dài hơn hai lần trung bình?
4. Hãy chọn ngẫu nhiên một *chữ* của văn bản. Mảnh chứa nó dài trung bình bao nhiêu? Hãy so với @lab:gtl-count-the-places: tính $\sum L^2/\sum L$ cho sáu mảnh.
:::

::: exercise exr:gtl-share-of-ends {level=3 kind=derivation}
Trong một dung dịch có hai loại đầu, mỗi loại có nồng độ $c$. Một đầu loại này khớp với một đầu loại kia với hằng số $K$, tính bằng L/mol.

1. Hãy suy ra tỉ lệ $f$ các đầu đã nối từ $K$ và $c$. Hãy chỉ ra rằng $f \approx Kc$ khi $Kc$ nhỏ.
2. Hãy lấy độ giữ của các mảnh dài trong @ex:gtl-four-letters-hold, $-15$ kJ/mol ở 37 °C. Tính $f$ cho 1 µmol/L và cho 1 mmol/L.
3. Làm như thế cho 1 µmol/L với vòng xoắn tự do $-1{,}7$ kJ/mol. Hai câu trả lời khác nhau bao nhiêu lần?
4. Ở nồng độ nào thì một nửa số đầu đã được nối?
5. Cả hai đầu nằm trên cùng một sợi. Cái gì thay vào chỗ của $c$?
:::

::: exercise exr:gtl-once-in-our-genome {level=3 kind=estimation}
Bộ gen người có 3,1 tỉ cặp.

1. Một từ phải có bao nhiêu chữ để có mặt ở đó khoảng một lần?
2. Một từ không đọc giống nhau trên cả hai mạch thì có thể nằm trên mạch này hoặc mạch kia. Điều này thay đổi câu trả lời thế nào?
3. Cần bao nhiêu chữ để một chỗ thứ hai xuất hiện do ngẫu nhiên trong chưa đến một phần trăm trường hợp?
4. Bộ gen của chúng ta không phải là một văn bản ngẫu nhiên. Có những đoạn xuất hiện trong đó hàng nghìn lần. Điều này làm gì với các câu trả lời của bạn?
:::

::: exercise exr:gtl-count-the-bonds {level=3 kind=estimation}
Trong rãnh rộng, một cặp A với T cho thấy ba nhóm theo thứ tự này: nhận một liên kết hydro, cho một, nhận một. Một cặp G với C cho thấy: nhận, nhận, cho. Với các cặp quay ngược, T với A và C với G, thứ tự bị đảo lại.

1. Hãy viết bốn mẫu. Enzyme phải sờ những nhóm nào để phân biệt được cả bốn, và như vậy cần ít nhất bao nhiêu liên kết?
2. Với sáu cặp thì cần ít nhất bao nhiêu liên kết, và có nhiều nhất bao nhiêu? Hãy so với con số 15 đến 20 của @sec:gtl-fingers.
3. Có bao nhiêu từ sáu chữ khác GAATTC ở đúng một chữ?
4. Giả sử một liên kết bị mất tốn 6 kJ/mol và một chữ sai làm mất hai liên kết. Một từ sai bị giữ kém hơn bao nhiêu lần ở 37 °C?
5. Hãy gộp các con số của câu 3 và câu 4. Có bao nhiêu nhát cắt sai cho một nhát cắt đúng, nếu enzyme chỉ phán xét bằng sức nắm và không bằng gì khác? Phép thử thứ hai trong @sec:gtl-fingers làm gì?
:::
