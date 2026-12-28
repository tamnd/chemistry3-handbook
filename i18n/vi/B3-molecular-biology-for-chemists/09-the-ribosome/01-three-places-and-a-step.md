---
title: Ba vị trí và một bước
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/01-three-places-and-a-step.md
source_hash: a37afde7
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở cuối chương trước, bạn có một lời nhắn, các RNA vận chuyển đã nạp và một danh sách 64 từ. Đó là toàn bộ hiểu biết cần đến. Nhưng nếu bạn cho cả ba vào một ống nghiệm thì không có protein nào hình thành. Không ai đọc các từ, và các amino acid ở yên chỗ của chúng. Còn thiếu một cỗ máy, và bây giờ chúng ta đi qua cỗ máy ấy.

## Những cái hạt trong tế bào {#sec:rbs-grains}

Năm 1955, George Palade nhìn các lát tế bào mỏng trong kính hiển vi điện tử. Ông thấy những hạt nhỏ sẫm màu, rộng 100 đến 150 Å, trên nhiều màng và cả ở giữa các màng [@palade1955]. Trong vài năm chúng có nhiều tên. Năm 1958, Howard Dintzis đề nghị từ *ribosome* [@wikipediaribosome2026]. Một tế bào có rất nhiều hạt như vậy: một tế bào *E. coli* đang lớn nhanh có khoảng 72 000. Gộp lại, chúng chiếm hơn một phần ba tất cả những gì còn lại khi đã lấy hết nước đi [@bionumbersribosomes2026].

::: definition def:rbs-translation (Sự dịch mã) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự dịch mã** một lời nhắn là việc làm ra một chuỗi protein từ một RNA thông tin. Mỗi từ ba chữ trong lời nhắn đặt vào một amino acid, theo thứ tự của các từ.
:::

::: definition def:rbs-ribosome (Ribosome) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Ribosome** là hạt làm công việc này. Nó có hai nửa, và mỗi nửa làm từ RNA dài và nhiều protein nhỏ. Nửa nhỏ giữ lời nhắn. Nửa lớn nối các amino acid.
:::

::: figure fig:rbs-two-halves {fig=b3-09-two-halves width=1}
Hai nửa và các bộ phận của chúng, ở *E. coli*. Các con số đến từ một trang đã gom chúng lại [@wikipediaribosome2026].
:::

@fig:rbs-two-halves là một danh sách bộ phận. Có hai điều nổi bật. Thứ nhất, khoảng hai phần ba khối lượng là RNA. RNA này không mang lời nhắn cho protein nào. Nó là một phần của cỗ máy, và nó có tên riêng, *RNA ribosome*. Thứ hai, có hơn năm mươi protein, thế mà chúng vẫn là phần nhỏ hơn. Hãy nhớ điều này, vì ở @sec:rbs-old-enzyme chúng ta sẽ hỏi phần nào trong hai phần ấy làm việc.

Hai nửa tách rời nhau khi không có việc gì. Chúng ghép lại quanh một lời nhắn, và lại tách ra ở cuối lời nhắn (@sec:rbs-start, @sec:rbs-stop).

## Ba vị trí {#sec:rbs-three-places}

Giữa hai nửa có chỗ cho ba RNA vận chuyển đứng cạnh nhau. Các vị trí mang tên bằng chữ cái.

- Vị trí A dành cho *amino acid* đến kế tiếp. Một RNA vận chuyển đã nạp tới đây.
- Vị trí P dành cho *peptide*, tức chuỗi đã làm được đến lúc này. Chuỗi treo trên RNA vận chuyển ở vị trí này.
- Vị trí E là *lối ra* (tiếng Anh là exit). Một RNA vận chuyển rỗng đứng ở đây trước khi rời đi.

Dọc theo lời nhắn, chúng đứng theo thứ tự E, P, A, từ phía 5′ sang phía 3′. Vậy một RNA vận chuyển đi từ A sang P rồi sang E, ngược với chiều bạn đọc các chữ. Hoặc, nếu bạn thích hơn, ribosome đi dọc theo lời nhắn về phía đầu 3′. Hai câu ấy nói cùng một điều.

::: figure fig:rbs-turn {fig=b3-09-turn-the-three-places interactive=turn-the-three-places width=1}
Ba RNA vận chuyển và một đoạn lời nhắn trong một ribosome của một vi khuẩn sống ở suối nước nóng. Các chỗ được đo thật [@pdb4y4p]. Các quả cầu vàng đánh dấu nơi một amino acid hay chuỗi sẽ treo vào. Mọi thứ khác bị bỏ ra. Trên màn hình bạn có thể xoay nó.
:::

Hãy thong thả với @fig:rbs-turn. Chúng tôi đã đo vài khoảng cách trong đó.

| Từ | Đến | Khoảng cách |
|---|---|---|
| đầu vàng ở A | đầu vàng ở P | 0,6 nm |
| đầu vàng ở P | đầu vàng ở E | 5,0 nm |
| ba chữ của RNA vận chuyển ở A | đầu vàng của nó | 8,5 nm |

Hai đầu ở A và P gần như chạm nhau, và liên kết mới hình thành ở đó. RNA vận chuyển ở E ngả ra xa 5 nm, quá xa để tham gia vào việc gì. Và từ thì ở xa liên kết. Chúng ta sẽ quay lại điều này ở cuối trang.

Tinh thể này có hai khuyết điểm mà bạn nên biết. Không có amino acid nào trên các RNA vận chuyển này. Còn cái ở E là một bản thứ hai của cái ở A, tình cờ đứng ở đó. Ba chữ của nó không ghép đôi với lời nhắn.

## Một bước {#sec:rbs-one-step}

Ribosome làm đi làm lại năm việc như nhau. Chúng tôi trình bày chúng bằng các từ của lời nhắn insulin.

::: figure fig:rbs-step {fig=b3-09-one-step-in-five-frames interactive=one-step-in-five-frames width=1}
Một lượt. Màu xanh dương là RNA vận chuyển giữ chuỗi lúc đầu. Màu cam là cái mang amino acid kế tiếp đến. Trên màn hình bạn đi qua hai lượt, có cả các chữ.
:::

1. **Đến.** Một RNA vận chuyển đã nạp trôi vào vị trí A. Một protein có tên EF-Tu giữ nó ở đầu có món hàng, và protein này mang theo một GTP, họ hàng gần của ATP [@wikipediaeftu2026].
2. **Thử.** Ba chữ của RNA vận chuyển gặp từ. Nếu chúng ghép đôi, ribosome đổi hình dạng một chút, và GTP bị cắt. EF-Tu buông ra và rời đi [@wikipediaeftu2026]. Nếu chúng không ghép đôi, RNA vận chuyển thường lại trôi ra, vẫn còn món hàng.
3. **Nối.** Chuỗi chuyển từ RNA vận chuyển ở P sang amino acid mới ở A. Bây giờ chuỗi dài thêm một, và nó treo ở A.
4. **Dời.** Lời nhắn và cả hai RNA vận chuyển dời đi ba chữ. Một protein thứ hai, EF-G, tham gia, và một GTP thứ hai bị cắt [@wikipediaefg2026].
5. **Rời.** RNA vận chuyển rỗng đi ra khỏi E. Từ kế tiếp đứng ở A, và A đang trống.

Hãy nhìn lại khung hình 3. Phần lớn mọi người chờ đợi rằng amino acid mới nhảy lên chuỗi. Thật ra là ngược lại. *Cả chuỗi nhảy sang amino acid mới.* Chuỗi có thể có ba hạt hay ba trăm hạt. Nhờ vậy ribosome giữ được một chuỗi cứ dài thêm mãi. Chuỗi luôn buộc vào một RNA vận chuyển, và cỗ máy giữ RNA vận chuyển ấy.

Điều này cũng cho bạn biết protein lớn lên theo chiều nào. Amino acid đầu tiên giữ nhóm amino tự do của nó đến cùng. Mỗi amino acid mới được thêm vào ở phía acid. Vậy đầu 5′ của lời nhắn là đầu amino của protein.

Một lượt nhanh bao nhiêu? Năm 1976, người ta đo nó ở *E. coli*: 17 amino acid trong một giây ở các tế bào lớn nhanh, và 12 ở các tế bào lớn chậm [@youngbremer1976]. Những bộ sưu tập khác nói khoảng 20 [@bionumbersrates2026].

::: example ex:rbs-how-long (Một chuỗi mất bao lâu?)
Lời nhắn của insulin có 110 từ ứng với một amino acid. Một ribosome cần bao lâu cho chuỗi này, với 20 từ trong một giây?
$$ t = \frac{110}{20\ \text{s}^{-1}} = \qty{5.5}{}\ \text{s} . $$

Một lượt mất $1/20\ \text{s} = 50\ \text{ms}$. Trong thời gian ấy cả năm việc xảy ra, và cả các lần ghé thăm của mọi RNA vận chuyển sai.

*Tính ngược lại.* Insulin được làm ra trong động vật, và ở đó các ribosome chậm hơn. Với 6 đến 9 từ trong một giây [@wikipediatranslation2026], cũng chuỗi ấy mất 12 đến 18 s. Đó vẫn là một thời gian ngắn cho một phân tử có 1680 nguyên tử.
:::

## Hai đầu không biết nhau {#sec:rbs-far-away}

Nhiều cuốn sách nói rằng ribosome *đọc từ rồi đi lấy amino acid*. Câu ấy tiện, và nó giấu đi điều thú vị nhất.

::: figure fig:rbs-far-away {fig=b3-09-words-meet-far-away width=1}
Từ được thử ở phía dưới, còn liên kết được tạo ra ở phía trên. Khoảng cách lấy từ @fig:rbs-turn. Các kích thước không theo đúng tỉ lệ.
:::

Không có gì được đi lấy cả. Các RNA vận chuyển đã nạp đủ loại trôi trong tế bào. Chúng va vào vị trí A một cách ngẫu nhiên, hết cái này đến cái khác, như người ta thử đẩy một cánh cửa. Với một từ cho trước chỉ có một hoặc hai loại khớp, mà một tế bào có vài chục loại. *Phần lớn những cái đến là sai, và chúng rời đi.*

Và cũng không có gì được đọc, theo nghĩa có ai đó hiểu nó. Phép thử diễn ra ở một đầu của RNA vận chuyển, trong nửa nhỏ. Liên kết được tạo ra ở đầu kia, trong nửa lớn, cách đó 8 nm. Một amino acid dài chưa đến 1 nm, nên nó không với tới từ được. Chỗ tạo liên kết nhận bất kì amino acid nào treo ở đó. Mối dây duy nhất giữa hai đầu là chính RNA vận chuyển, và một enzyme đã nạp nó từ lâu trước đó (@sec:cdn-loading).

Vậy ribosome làm hai việc đơn giản. Nó hỏi ba cặp có khớp không, và nó khép một liên kết. Trang kế tiếp nói về liên kết, và trang sau đó nói về câu hỏi.

::: check chk:rbs-where-is-the-chain
::: figure fig:rbs-check-chain {fig=b3-09-check-where-is-the-chain width=1}
Ba hình của một ribosome. Một trong số đó không bao giờ có thể có.
:::

1. Hình nào trong @fig:rbs-check-chain không thể có, và vì sao?
2. Hãy xếp hai hình kia theo thứ tự. Điều gì xảy ra giữa chúng?
3. Điều gì phải xảy ra trước khi RNA vận chuyển đã nạp kế tiếp có thể đến?
:::
