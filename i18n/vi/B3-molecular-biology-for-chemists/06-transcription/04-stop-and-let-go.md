---
title: Dừng lại và buông ra
source: content/B3-molecular-biology-for-chemists/06-transcription/04-stop-and-let-go.md
source_hash: e0faba6e
translator: agent:vi-2026-12
reviewed_by: ""
---

Một quyển sách có trang cuối. Cỗ máy thấy gì ở đó? Trong thư viện của ta không có trang trắng, vì quyển tiếp theo bắt đầu ngay. Và cỗ máy giữ lời nhắn của nó bằng mười cặp và nắm chặt DNA, vì vậy nó sẽ không tình cờ rơi ra. Phải có thứ gì *làm cho* nó buông ra.

Có một cách làm việc này đơn giản đến mức bạn vẽ được nó lên một cái khăn giấy. Nó không cần protein nào khác. Lời nhắn tự làm lấy.

## Một cái nút và một cái đuôi trơn {#sec:trx-hairpin}

Gần cuối nhiều gen của *E. coli*, lời nhắn có hai đoạn đặc biệt [@wikipediabacterialtranscription2026].

::: figure fig:trx-hairpin {fig=b3-06-hairpin-and-u width=1}
Đoạn cuối của một lời nhắn tự đặt ra. Một đoạn giàu G và C gập lại lên chính nó. Sau nó là một hàng U, và chỉ còn những chữ U này giữ lời nhắn trên mạch được đọc.
:::

1. *Một đoạn ghép đôi với chính nó.* Nó có một chuỗi chữ và, xa hơn một chút, các chữ bạn của chúng theo thứ tự ngược lại. Ngay khi cả hai đã rời cỗ máy, chúng tìm thấy nhau và tạo thành một chuỗi xoắn nhỏ có một vòng, gọi là một *kẹp tóc*. Nó giàu G và C, vì vậy nó chắc (@sec:dna-rna-folds).
2. *Một hàng U.* Khi kẹp tóc hình thành, cỗ máy đang viết hết U này đến U khác. Vậy những cặp cuối cùng giữa lời nhắn và mạch được đọc đều là cặp U với A.

Kẹp tóc hình thành ngay sau lưng cỗ máy và giật lời nhắn. Cỗ máy khựng lại một lát ở hàng U. Và hàng U không giữ nổi. Lời nhắn tuột ra, bong bóng khép lại, và cỗ máy rời DNA.

## Vì sao là U? {#sec:trx-weak-end}

Vì sao các chữ cuối phải là U? Cặp yếu nào cũng được chăng? Ở đây hoá học có một bất ngờ nhỏ.

Bạn có thể nghĩ thế này: U ghép đôi với A bằng hai liên kết hydrogen, cũng y như T, vậy các cặp U với A phải tốt ngang các cặp T với A. Năm 1980, Martin và Tinoco đo những chuỗi xoắn ngắn có một mạch RNA và một mạch DNA. Họ lấy năm cặp như thế liền nhau, với một cặp G và C ở mỗi đầu. Ở nhiệt độ phòng, chuỗi xoắn có U trong RNA và A trong DNA kém bền ít nhất 200 lần so với chuỗi xoắn có A trong RNA và T trong DNA [@martin1980]. Trên giấy hai chuỗi trông gần như nhau. Điều tạo ra sự khác nhau là các cặp nằm *chồng lên nhau* như thế nào, chứ không phải các liên kết bắc ngang (@law:dna-neighbours).

Một nghiên cứu năm 2020 đã đo cả mười sáu bậc cho một mạch RNA và một mạch DNA [@banerjee2020].

::: figure fig:trx-weak-end {fig=b3-06-weak-end width=1}
Mỗi bậc từ một cặp đến cặp tiếp theo giữ một chuỗi xoắn RNA với DNA chặt đến mức nào, ở 37 °C và với ít muối. Các chữ là chữ của RNA. Bậc từ U đến U không giữ gì cả.
:::

Bậc từ G đến G cho 9,6 kJ/mol. Bậc từ A đến U cho 1,7. Còn bậc từ U đến U cho *ít hơn cả không*: nó tốn 0,8 kJ/mol.

Bây giờ hãy so sánh hai đoạn cuối. Chín cặp đã thấy trong 6ALH, với lời nhắn GGAGAGGUA, giữ với khoảng 42 kJ/mol. Một hàng chín U thì ra 18 kJ/mol ở phía sai. Một chuỗi xoắn như thế không giữ được, dù chỉ trong chốc lát. Trong cỗ máy, nó chỉ giữ được vì protein ôm lấy nó. (Cả hai phép tính đều kể cái giá để khởi đầu một chuỗi xoắn, 8 đến 11 kJ/mol.)

Vậy hai tín hiệu chia nhau công việc. Kẹp tóc kéo, và hàng U không có gì để ghì lại.

::: check chk:trx-no-hairpin
::: figure fig:trx-check-hairpin {fig=b3-06-check-remove-the-hairpin width=1}
Ba đoạn cuối của lời nhắn, tự đặt ra. Cả ba được vẽ đứng, như thể hai nhánh của chúng đã ghép đôi. Ở hai đoạn trong số đó, có thứ đã bị thay đổi.
:::

1. Lời nhắn nào trong ba lời nhắn rời ra tốt?
2. Mỗi lời nhắn còn lại thiếu gì?
3. Trong lời nhắn c, bốn chữ của nhánh phải đã bị thay đổi. Hãy để yên nhánh này. Bạn sẽ đổi bốn chữ nào của nhánh kia để nó hoạt động trở lại?
:::

*E. coli* còn có một cách thứ hai. Một protein tên là rho ngồi xuống lời nhắn, chạy theo cỗ máy và kéo lời nhắn ra khi nó đuổi kịp [@wikipediabacterialtranscription2026]. Trong tế bào người, đoạn cuối lại được làm theo một cách khác nữa: lời nhắn bị *cắt*, trong khi cỗ máy vẫn còn chạy tiếp (@sec:rnp-cap-and-tail).

Bạn có thấy thiếu codon kết thúc không? Nó chẳng liên quan gì đến chuyện này. Một codon kết thúc nói với *ribosome* protein hết ở đâu. Cỗ máy của chương này chạy qua nó như qua mọi chữ khác, và nó còn đi tiếp một quãng khá dài. Ta sẽ trở lại chuyện này ở @mis:trx-stop-codon.

## Một lỗi nhỏ và một cuộc đời ngắn {#sec:trx-mistakes}

Cỗ máy có mắc lỗi không? Có, và nhiều hơn hẳn cái chạc ở Chương 4. Trong các lời nhắn của *E. coli*, người ta tìm thấy 46 chữ sai trong một triệu [@traverse2016]. Đó là một trong 22 000. Trong một bản chép DNA của *E. coli*, đó là một trong năm tỉ.

Ở đây cũng có lần nhìn thứ hai. Khi một chữ sai đã vào chỗ, cỗ máy bị kẹt, lùi lại một bước và cắt bỏ một mẩu hai chữ. Rồi nó đi tiếp [@wikipediarnapolymerase2026]. Nhưng không có lần kiểm tra thứ ba, và không có khâu sửa chữa nào đến sau đó.

::: example ex:trx-wrong-messages (Bao nhiêu lời nhắn không có lỗi?)
Lấy một lời nhắn 1000 chữ và một tỉ lệ lỗi $4{,}6 \times 10^{-5}$ cho mỗi chữ. Mọi chữ đều phải đúng:

$$ (1 - \qty{4.6}{} \times 10^{-5})^{1000} = \qty{0.955}{} . $$

Vậy 95,5 phần trăm số lời nhắn này lành lặn, và 4,5 phần trăm có ít nhất một chữ sai.

*Kiểm tra.* Trung bình một lời nhắn có $1000 \times 4{,}6 \times 10^{-5} = 0{,}046$ lỗi. Với một số nhỏ như thế, tỉ lệ lời nhắn hỏng phải nhỏ hơn 4,6 phần trăm một chút, và đúng là vậy.

*Nhìn lại.* Nghiên cứu đã đếm những gì sai trong lời nhắn. Một chữ có thể bị đặt sai, hoặc về sau nó mới bị tổn thương. Con số gồm cả hai.
:::

Một trong hai mươi lời nhắn có lỗi! Tế bào có nên lo không?

::: example ex:trx-why-errors-matter-less (Cùng một lỗi ở hai chỗ)
Hãy đặt một chữ sai vào *gen*, và một chữ sai vào một *lời nhắn*. Điều gì xảy ra trong một giờ tiếp theo?

*Trong lời nhắn.* Lời nhắn của một vi khuẩn sống khoảng năm phút. Trong thời gian ấy nó có thể được đọc đến khoảng 40 lần [@traverse2016]. Vậy có chừng 40 protein mang một phần sai. Nhưng các chị em của nó, làm từ cùng gen ấy, thì đúng. Sau một giờ, lời nhắn sai không còn lại gì.

*Trong gen.* Từ nay mọi lời nhắn đều có lỗi, và mọi protein cũng vậy. Sau lần phân chia tiếp theo, cả hai tế bào con có thể có nó, và cứ thế mãi mãi.

*Kiểm tra.* Tế bào cẩn thận gấp 200 000 lần ở nơi mà một lỗi sẽ ở lại: $4{,}6 \times 10^{-5}$ trong lời nhắn so với $2{,}1 \times 10^{-10}$ trong bản chép DNA.

*Nhìn lại.* Cẩn thận thì tốn kém (@sec:rpl-race). Bạn đọc soát một quyển sách, và bạn không đọc soát một tờ giấy ghi đồ đi chợ. Không phải cỗ máy này kém hơn. Công việc của nó là một công việc khác.
:::
