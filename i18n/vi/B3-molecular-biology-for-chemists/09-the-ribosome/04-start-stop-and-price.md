---
title: Bắt đầu, kết thúc và cái giá
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/04-start-stop-and-price.md
source_hash: 4e88cef8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ribosome đang đi là một chuyện đơn giản. Những lúc khó là từ đầu tiên và từ cuối cùng. Ở từ đầu tiên, một sai sót chỉ một chữ làm hỏng toàn bộ văn bản (@sec:cdn-three-frames). Ở từ cuối cùng, chuỗi phải được cắt khỏi cái giữ nó. Và khi xong xuôi, phải có ai đó trả tiền.

## Tìm từ đầu tiên {#sec:rbs-start}

Không có khoảng trống nào trước từ đầu tiên, và cũng không có tấm biển nào nói "bắt đầu ở đây" với một người đọc chẳng biết gì. Vậy cỗ máy tìm ra nó bằng cách nào? Các sinh vật có hai câu trả lời.

::: figure fig:rbs-start {fig=b3-09-start-in-the-right-frame width=1}
Hai cách đến từ đầu tiên. Phía trên, một cặp đoạn ngắn định chỗ; lời nhắn này là tự đặt ra. Phía dưới, nửa nhỏ đi từ đầu mút vào; đây là các chữ 52 đến 68 của lời nhắn insulin.
:::

**Một vi khuẩn** dùng một cặp đoạn ngắn. Năm 1974, John Shine và Lynn Dalgarno đọc những chữ cuối của RNA dài trong nửa nhỏ. Họ thấy các chữ này có thể ghép đôi với một đoạn ngắn đứng trước từ đầu tiên trong vài lời nhắn [@shinedalgarno1974]. Một năm sau, Joan Steitz và Karen Jakes thấy hai thứ ấy giữ lấy nhau, lời nhắn và RNA ribosome, thành một cặp [@steitzjakes1975]. Ở *E. coli*, đoạn ấy viết là AGGAGGU, và nó nằm cách AUG khoảng tám chữ về phía trước [@wikipediashinedalgarno2026]. Khi nó đã ghép đôi, AUG nằm ở vị trí P. Vậy khung đọc được định bằng một chuỗi xoắn kép nhỏ, và không ai phải đếm.

**Một động vật** không có đoạn như thế. Nửa nhỏ ngồi xuống ở đầu 5′, tại cái mũ (@sec:rnp-cap-and-tail). Rồi nó đi dọc theo lời nhắn cho đến khi gặp AUG đầu tiên [@wikipediatranslation2026]. Trong lời nhắn insulin, đó là ở các chữ 60 đến 62. Bạn đã làm như thế bằng ngón tay ở @sec:cdn-find-the-frame.

Trong cả hai trường hợp, RNA vận chuyển đầu tiên mang methionine, và nó là cái duy nhất đi thẳng vào vị trí P. Rồi nửa lớn hạ xuống phía trên, và lượt năm việc bắt đầu.

Quy tắc này cũng có ngoại lệ. Ở *E. coli*, 83 % số gen bắt đầu bằng AUG, 14 % bằng GUG và 3 % bằng UUG [@wikipediastartcodon2026]. Ngay cả ở đó amino acid đầu tiên vẫn là methionine, vì cùng một RNA vận chuyển mở đầu được dùng [@wikipediastartcodon2026].

## Từ cuối cùng {#sec:rbs-stop}

Không có RNA vận chuyển nào cho UAA, UAG và UGA. Có phải ribosome dừng lại vì không có gì đến? Trong một thời gian dài, điều này có vẻ có thể. Năm 1967, Mario Capecchi thấy rằng có một thứ đến thật. Nhưng đó là một protein chứ không phải RNA vận chuyển [@wikipediareleasefactor2026].

::: figure fig:rbs-stop {fig=b3-09-stop-word width=1}
Phần cuối của lời nhắn insulin. Từ AAC đứng ở vị trí P và từ kết thúc UAG đứng ở vị trí A. Hình dạng của protein chỉ là vẽ phác.
:::

Protein này gọi là *yếu tố giải phóng*. Nó có hình dạng gần như một RNA vận chuyển, và nó đứng ở vị trí A theo cùng một cách. Một đầu chạm vào từ kết thúc. Đầu kia với tới chỗ tạo ra các liên kết. Ở đó nó giúp một phân tử nước làm điều mà nhóm amino của amino acid kế tiếp sẽ làm. Nước tấn công ester, và chuỗi rời ra với một nhóm acid tự do ở đầu của nó [@wikipediareleasefactor2026].

Hãy nhìn lại phần hoá học. Đó là bước 3 với một bên tham gia khác. Nếu một amine tấn công, chuỗi dài ra. Nếu nước tấn công, chuỗi hoàn thành. *Chỗ tạo liên kết không biết sự khác nhau ấy.* Vì vậy điều quan trọng là nước không lọt vào sớm hơn.

## Bốn liên kết cho một amino acid {#sec:rbs-price}

Bây giờ đến hoá đơn. Chúng ta đếm bằng liên kết phosphate, vì đó là đồng tiền của tế bào. Một liên kết trả được khoảng 50 kJ/mol ở đó (@ex:nrg-per-day).

| Việc gì | Số liên kết phosphate cho một amino acid |
|---|---|
| Nạp RNA vận chuyển (ATP thành AMP) | 2 |
| Phép thử ở vị trí A (GTP thành GDP) | 1 |
| Liên kết giữa hai amino acid | 0 |
| Dời đi ba chữ (GTP thành GDP) | 1 |
| Tổng cộng | 4 |

Hàng thứ ba làm phần lớn mọi người ngạc nhiên. Bản thân liên kết không tốn gì ở ribosome. Nó đã được trả tiền lúc nạp, như chúng ta đã thấy ở @sec:rbs-amine. Tổng chính xác cho một chuỗi $n$ amino acid là $4n - 1$ [@wikipediatranslation2026], vì amino acid đầu tiên đi thẳng vào vị trí P. Với một chuỗi dài, chúng ta nói là $4n$.

::: example ex:rbs-price (Cái giá của một chuỗi)
Chuỗi 110 amino acid mà từ đó insulin được cắt ra tốn bao nhiêu? Con số này ra sao so với thứ mà các liên kết cần?

Nó cần $4 \times 110 = 440$ liên kết phosphate. Với một mol amino acid trong chuỗi, đó là
$$ 4 \times 50\ \text{kJ/mol} = 200\ \text{kJ/mol} . $$

Bản thân một liên kết peptide chỉ nằm cao hơn hai phần của nó 8 đến 16 kJ/mol trong nước [@wikipediapeptidebond2026]. Vậy tế bào trả gấp từ 12 đến 25 lần thứ mà liên kết cần.

*Tính ngược lại.* $200/16 = 12{,}5$ và $200/8 = 25$. Một mol chuỗi trọn vẹn tốn $440 \times 50\ \text{kJ} = 22\,000\ \text{kJ}$, và một mol như thế nặng khoảng 12 kg.
:::

::: figure fig:rbs-price {fig=b3-09-price-of-a-protein width=1}
Cái giá của một mol amino acid trong chuỗi insulin. Lời nhắn có 465 chữ, và mỗi chữ tốn hai liên kết phosphate. Tính với 50 kJ/mol cho một liên kết.
:::

Tất cả phần còn lại đi đâu? Thành nhiệt, và đó không phải là lãng phí. Nó mua *trật tự*. Một nồi amino acid cộng với nhiệt cho các chuỗi theo thứ tự nào cũng được. Ở đây 110 amino acid đứng theo một thứ tự, và mỗi chỗ đều đã được thử. Hai GTP trả cho phép thử và cho chiều của bước đi. Một cỗ máy không có cái giá nào sẽ đi tới rồi đi lui, và nó chỉ có một phép thử.

@fig:rbs-price cho thấy thêm một điều. Nếu một lời nhắn chỉ dùng một lần thì nó tốn hơn protein. Vì vậy một lời nhắn được dùng đi dùng lại.

## Nhiều ribosome cùng lúc {#sec:rbs-many}

Ribosome thứ hai không đợi đến khi ribosome thứ nhất xong. Ngay khi từ đầu tiên trống, nó có thể bắt đầu.

::: figure fig:rbs-many {fig=b3-09-many-at-once width=1}
Năm ribosome trên một lời nhắn. Cái nào bắt đầu trước?
:::

Một hàng như thế gọi là *polysome*. Nó được mô tả lần đầu năm 1962 [@wikipediapolysome2026]. Ribosome ở bên phải trong @fig:rbs-many bắt đầu trước, nên nó có chuỗi dài nhất. Tất cả đều làm ra cùng một protein.

Ở một vi khuẩn, ribosome đầu tiên thậm chí không đợi đến cuối lời nhắn. Năm 1970, Oscar Miller và cộng sự trải phần bên trong của các tế bào vỡ ra dưới kính hiển vi điện tử. Họ thấy hai công việc gắn với nhau: các ribosome ngồi trên một lời nhắn còn đang được làm [@miller1970]. Trong một tế bào có nhân thì không thể như vậy. Ở đó lời nhắn được làm ra và cắt ở bên trong, còn các ribosome ở bên ngoài.

::: check chk:rbs-bill
::: figure fig:rbs-check-bill {fig=b3-09-check-count-the-bonds width=1}
Ba hoá đơn cho một chuỗi 300 amino acid. Một hoá đơn đúng, nếu không kể phần sửa nhỏ cho amino acid đầu tiên.
:::

1. Hoá đơn nào trong @fig:rbs-check-bill đúng? Mỗi hoá đơn kia sai ở đâu?
2. Một mol chuỗi này tốn bao nhiêu kJ, với 50 kJ/mol cho mỗi liên kết phosphate?
:::
