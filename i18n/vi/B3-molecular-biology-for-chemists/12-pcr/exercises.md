---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/12-pcr/exercises.md
source_hash: 44c6f413
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi ống không có nguồn đều tự đặt ra cho trang này. Khi không nói gì khác, hãy lấy hiệu suất bằng 1.

## Những bước đầu tiên

::: exercise exr:pcr-twenty-cycles {level=1 kind=computation}
Một ống có 50 mạch kép mang văn bản đúng.

1. Sau 20 chu kì có bao nhiêu mạch kép?
2. Với hiệu suất 0,9 thì bao nhiêu? Và với 0,8?
3. Với 0,9 bạn được bao nhiêu phần của kết quả tốt nhất?
4. Ống với 0,9 cần thêm bao nhiêu chu kì để đuổi kịp?
:::

::: exercise exr:pcr-eight-cycles {level=1 kind=computation}
Bạn bắt đầu với một mạch kép.

1. Sau tám chu kì có bao nhiêu mạch kép, và bao nhiêu mạch trong đó có hai đầu định sẵn?
2. Có bao nhiêu mạch đơn dài với một đầu định sẵn?
3. Ở chu kì nào lần đầu tiên hơn chín phần mười số mạch kép là mạch ngắn?
4. Bạn bắt đầu với 1000 mạch kép chứ không phải một. Câu trả lời cho phần 3 có đổi không?
:::

::: exercise exr:pcr-which-end {level=1 kind=context views=true}
Đây là một đoạn gen của insulin với chỗ của đoạn mồi chỉ sang phải, và vài chữ xung quanh.

5′-AGCCGCAGCCTTTGTGAACCAACACCTGTG-3′

1. Hãy viết mạch kia bên dưới nó, kèm các đầu.
2. Đoạn mồi chỉ sang phải là AGCCTTTGTGAACCAACACC. Nó bám vào mạch nào trong hai mạch? Hãy vẽ nó ở đó thành một mũi tên.
3. Enzyme thêm chữ nào trước tiên?
4. Một sinh viên đặt đoạn mồi là CCACAACCAAGTGTTTCCGA, "vì mạch dưới được đọc từ phía bên kia". Sinh viên ấy đã viết gì? Từ này có chỗ nào trong đoạn trên không?
:::

::: exercise exr:pcr-five-cycles {level=1 kind=computation}
Hai ống với cùng hỗn hợp vượt vạch ở 19,3 và ở 24,3.

1. Ống nào có nhiều hơn?
2. Nhiều hơn bao nhiêu lần, với hiệu suất 1, 0,9 và 0,8?
3. Bạn không biết hiệu suất. Bạn có thể nói điều gì mà không thấy áy náy?
:::

## Hai ý cùng một lúc

::: exercise exr:pcr-word-in-e-coli {level=2 kind=computation}
Bộ gen của *E. coli* có 4,64 triệu cặp.

1. Bạn dự đoán một từ cho trước dài 18 chữ tình cờ có mặt trong đó bao nhiêu lần? Hãy đếm cả hai mạch.
2. Độ dài nhỏ nhất mà ở đó bạn dự đoán chưa đến một lần khớp là bao nhiêu?
3. Với bộ gen người, độ dài nhỏ nhất là 17. Vì sao bạn chỉ cần thêm vài chữ cho một văn bản dài gấp 660 lần?
4. Hãy nêu một lí do vì sao một bộ gen thật không theo phép đếm này.
:::

::: exercise exr:pcr-two-bands {level=2 kind=data views=true}
::: figure fig:pcr-problem-bands {fig=b3-12-problem-two-bands width=1}
Các bản chép từ ba ống, xếp theo độ dài. Bản ngắn chạy xuống xa hơn. Tự đặt ra cho trang này.
:::

Cả ba ống trong @fig:pcr-problem-bands đều có hai đoạn mồi cho gen của chúng ta.

1. Trong ống 1 có gì, và trong ống 2 có gì?
2. Ống 3 cho thấy cả hai độ dài. Hãy đưa ra hai cách giải thích.
3. Trong ống 3, hai dải sáng như nhau. Chất màu đếm các cặp. Loại bản chép nào có số lượng nhiều hơn, và nhiều hơn bao nhiêu?
4. Cả hai loại bắt đầu với cùng số phân tử. Hãy nêu một lí do vì sao bản ngắn có thể thắng bản dài.
:::

::: exercise exr:pcr-yield-from-a-ladder {level=2 kind=data}
Một cái thang trong một lần chạy cho các điểm vượt vạch này.

| Số bản | 1000 | 10 000 | 100 000 | 1 000 000 |
| --- | ---: | ---: | ---: | ---: |
| $C_\mathrm{q}$ | 25,4 | 21,8 | 18,2 | 14,6 |

1. Độ dốc là bao nhiêu, và hiệu suất là bao nhiêu?
2. Một ống chưa biết vượt vạch ở 20,0. Nó đã có bao nhiêu bản?
3. Một ống chưa biết khác vượt vạch ở 31. Vì sao bạn nên cẩn thận với nó?
4. Các điểm thật không nằm gọn trên một đường thẳng như thế. Câu trả lời nào trong hai câu của bạn chịu thiệt nhiều hơn vì điều này?
:::

::: exercise exr:pcr-wrong-primer {level=2 kind=context views=true}
Hãy nhìn lại đoạn mồi tồi GCATTGTTCCACAATGCCAC trong @fig:pcr-folds.

1. Hãy vẽ mạch ấy khi gấp. Những chữ nào ghép đôi, và những chữ nào tự do?
2. Ở 57 °C, nếp gấp của nó gần như chẳng đáng giá gì: $+0{,}2$ kJ/mol. Bao nhiêu phần số mạch đang gấp?
3. Ở 37 °C, nếp gấp giữ với 12,7 kJ/mol. Cứ bao nhiêu mạch thì có một mạch đang mở?
4. Đầu 3′ của đoạn mồi vẫn tự do trong nếp gấp này. Vì sao điều đó không cứu được nó?
5. Đoạn mồi tốt chỉ sang trái cũng gấp. Vì sao không ai bận tâm?
:::

::: exercise exr:pcr-long-copies-with-faults {level=2 kind=computation}
Các bản chép của gen chúng ta có 1024 chữ. Một enzyme sai một lần trong 9000 chữ.

1. Xác suất để một mạch mới không có lỗi mới là bao nhiêu?
2. Sau 30 chu kì, bao nhiêu phần số mạch không có lỗi?
3. Trung bình một mạch có bao nhiêu lỗi?
4. Với một enzyme sai một lần trong 100 000 chữ thì tỉ lệ ấy là bao nhiêu?
5. Bạn đọc cả đám đông bản chép ở một chữ. Với enzyme đầu tiên, tỉ lệ sai ở đó lớn bao nhiêu?
:::

::: exercise exr:pcr-mean-of-one {level=2 kind=computation}
Khi rất nhiều phân tử được chia cho rất nhiều ống, trung bình $m$ phân tử cho mỗi ống, thì một tỉ lệ $\mathrm{e}^{-m}$ số ống vẫn rỗng.

1. Trung bình mỗi ống có một phân tử. Bao nhiêu phần số ống không có phân tử nào?
2. Trung bình phải lớn bao nhiêu để một ống rỗng trong chưa đến một trên hai mươi trường hợp?
3. Một mẫu được chia vào 20 000 giọt nhỏ, và 14 000 giọt vẫn tối. Đã có bao nhiêu phân tử?
4. Chỉ 6000 giọt sáng lên. Vì sao số phân tử lớn hơn con số này?
:::

::: exercise exr:pcr-odd-curve {level=2 kind=data}
::: figure fig:pcr-problem-odd {fig=b3-12-problem-odd-curve width=1}
Hai ống trên thang logarit. Cả hai vượt vạch ở chu kì 25. Tự đặt ra cho trang này.
:::

1. Trong một chu kì, mỗi ống trong hai ống ở @fig:pcr-problem-odd tăng gấp bao nhiêu?
2. Cả hai có cùng điểm vượt vạch. Chúng có bắt đầu với cùng số bản không?
3. Lúc đầu ống chậm có nhiều gấp bao nhiêu lần?
4. Một chương trình coi hai ống là bằng nhau, vì nó chỉ nhìn điểm vượt vạch. Bạn muốn thấy hình nào trong mỗi bài báo đưa ra những con số như thế?
:::

::: exercise exr:pcr-tell-a-friend {level=2 kind=context}
Một người bạn đọc thấy: "Phòng thí nghiệm đã tìm thấy DNA của cá hồi trong nước hồ bằng PCR."

1. Hãy viết *một* câu nói lên điều phòng thí nghiệm đã thấy trong ống.
2. Bạn của bạn kết luận rằng có một con cá hồi sống trong hồ. Hãy nêu hai lối khác mà văn bản ấy có thể đã đến đó.
3. Cái hồ bên cạnh nói "không". Hãy nêu hai lí do khác với "không có cá hồi".
4. Bây giờ hãy kể lại cả câu chuyện trong hai câu mà bạn của bạn nhớ được.
:::

## Cho một buổi tối dài

::: exercise exr:pcr-derive-the-count {level=3 kind=derivation}
Hãy dẫn ra @law:pcr-short-ones.

1. Sau $n$ chu kì có bao nhiêu mạch đơn, nếu mạch nào cũng được chép trong mỗi chu kì?
2. Hãy chứng tỏ rằng số mạch dài với một đầu định sẵn là $2n$.
3. Từ đó suy ra bao nhiêu mạch ngắn?
4. Mỗi mạch ngắn đã được viết trên một khuôn dài hoặc một khuôn ngắn. Hãy chứng tỏ rằng số mạch kép gồm hai mạch ngắn là $2^n - 2n$.
5. Những cặp đầu tiên như thế đến ở chu kì ba. Dòng nào trong lời dẫn của bạn nói điều này?
:::

::: exercise exr:pcr-derive-the-ladder {level=3 kind=derivation}
1. Hãy bắt đầu với @eq:pcr-at-the-line và dẫn ra đường thẳng của @eq:pcr-ladder. $a$ là gì?
2. Hãy chứng tỏ rằng độ dốc không phụ thuộc vào chỗ kẻ cái vạch cho ánh sáng, chừng nào hiệu suất không đổi.
3. Trong cái thang thật thì độ dốc có đổi: $-3{,}44$, $-3{,}50$ và $-3{,}58$ khi cái vạch ở 0,05, 0,1 và 0,2. Giả thiết nào không được thoả mãn?
4. Mỗi nấc của một cái thang là $s$ lần, và có người nghĩ rằng nó là mười lần. Hãy chứng tỏ rằng hiệu suất sai là $(1 + y)^{\ln 10/\ln s} - 1$. Người ấy tìm được gì khi $y = 0{,}9$ và $s = 9$?
:::

::: exercise exr:pcr-until-they-run-out {level=3 kind=estimation}
Một ống có $10^{13}$ đoạn mồi mỗi loại.

1. Nó bắt đầu với 1000 khuôn. Sau bao nhiêu chu kì hoàn hảo thì hết đoạn mồi?
2. Còn với hiệu suất 0,9?
3. Nó bắt đầu với một khuôn duy nhất. Bây giờ là bao nhiêu chu kì hoàn hảo?
4. Sự tăng bắt đầu chậm lại khi số bản chép bằng một phần trăm số đoạn mồi. Trong phần 1, đó là ở chu kì nào?
5. Phòng thí nghiệm bên cạnh nói: "Chúng tôi chạy 60 chu kì cho chắc." Bạn sẽ hỏi gì?
:::

::: exercise exr:pcr-hard-idea-lucky-find {level=3 kind=context}
Hãy đọc phần lịch sử trong ghi chú của chương này trước.

1. Những thành phần nào của phương pháp đã được biết trước năm 1983? Hãy liệt kê chúng.
2. Kary Mullis nói rằng trong sơ đồ không có lấy một điều chưa biết. Vậy cái mới là gì?
3. Phần nào bạn gọi là một phát hiện may mắn, và vì sao?
4. Lần thử đầu tiên chạy không có chu kì và không cho thấy gì. Đằng sau nó là hi vọng nào, và nó thất bại ở đâu?
5. Một đồng nghiệp nói: "Mọi thành phần đều đã biết thì không đáng một giải thưởng." Hãy lập luận ủng hộ và phản đối, mỗi bên ba câu.
:::
