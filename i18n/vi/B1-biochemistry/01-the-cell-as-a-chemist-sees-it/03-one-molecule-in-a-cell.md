---
title: Một phân tử trong tế bào
source: content/B1-biochemistry/01-the-cell-as-a-chemist-sees-it/03-one-molecule-in-a-cell.md
source_hash: b3475db0
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn biết 1 mol/L nghĩa là gì trong một cái chai. Còn trong một căn phòng nhỏ đến mức bạn có thể tự tay ghi lại từng phân tử, thì nồng độ nghĩa là gì?

## Một trăm bản sao {#sec:cel-hundred-copies}

::: example ex:cel-one-copy (Nồng độ của một phân tử)
Trong một vi khuẩn 1 fL có đúng một phân tử của một loại nào đó. Nồng độ của loại ấy là bao nhiêu?

*Lời giải.* Một phân tử là $1/(6{,}02 \times 10^{23})$ mol, và căn phòng là $10^{-15}$ L.
$$ c = \frac{1}{\qty{6.02}{} \times 10^{23} \times 10^{-15}\ \text{L}} = \qty{1.7}{} \times 10^{-9}\ \text{mol/L} = \qty{1.7}{}\ \text{nmol/L}. $$

*Kiểm tra.* Hãy tính ngược lại. Trong 1 fL, dung dịch 1 nmol/L có $10^{-9} \times 10^{-15} \times 6{,}02 \times 10^{23} = 0{,}6$ phân tử. Vậy trong một vi khuẩn, 1 nmol/L là *khoảng một phân tử cho mỗi tế bào*. Những người làm việc với vi khuẩn thuộc lòng quy tắc này.
:::

Bây giờ câu hỏi ở trang đầu tự có câu trả lời. Một trăm bản sao là 170 nmol/L, hay 0,17 µmol/L. Trong ba lựa chọn, *1 µmol/L* là gần nhất, mà ngay cả số ấy cũng lớn gấp sáu lần. Nếu bạn đã đoán 1 mmol/L, bạn không cô đơn đâu. Một trăm cái gì đó nghe như nhiều lắm. Nhưng 1 mmol/L phải là 600 000 bản sao, và 1 mol/L phải là 600 triệu (@fig:cel-copies).

::: figure fig:cel-copies {fig=b1-01-copies-to-concentration width=0.9}
Từ số bản sao đến nồng độ, cho một vi khuẩn 1 fL và cho một tế bào người 2000 fL. Cũng chừng ấy bản sao, nhưng trong tế bào lớn chúng loãng hơn 2000 lần. Hình tính ra.
:::

Trong công thức, thể tích quan trọng chẳng kém gì số đếm. Tế bào người nuôi trong đĩa, loại có tên là HeLa, có khoảng 2000 fL [@bionumberscellsize2026]. Ở đó, một trăm bản sao là 0,083 nmol/L. Muốn có cùng nồng độ, một tế bào lớn cần nhiều bản sao hơn hẳn cho mọi thứ, và vì thế nó có khoảng mười tỉ protein chứ không phải ba triệu. Trong @fig:cel-size, bạn có thể cho tế bào lớn lên và theo dõi.

::: figure fig:cel-size {fig=b1-01-cell-size-slider width=1 interactive=cell-size}
Cũng một trăm bản sao ấy trong những tế bào có bốn cỡ. Trên trình đọc, bạn chọn thể tích, và con số dưới tế bào thay đổi theo. Trong bản in, @fig:cel-copies có cùng kết quả trên một đường.
:::

Với tế bào, số bản sao ít nghĩa là gì? Hãy nghĩ đến một protein có ba bản sao. Khi tế bào chia đôi, mỗi bản đi về bên này hoặc bên kia. Cứ bốn lần chia thì có một lần, một tế bào con nhận cả ba bản, còn chị em của nó *không* nhận bản nào. Bạn tìm ra con số một phần tư ấy bằng cách đếm: mỗi bản có hai ngả, nên có $2^3 = 8$ trường hợp, và trong hai trường hợp, mọi bản đều về một bên. Một đường cong nồng độ trơn tru không cho thấy điều này. Những số nhỏ thì nhảy.

## Ba mươi tư proton {#sec:cel-thirty-four}

Đây là một phép đếm làm hầu như ai cũng ngạc nhiên. pH trong tế bào *E. coli* nằm giữa 7,2 và 7,8 [@bionumbersph2026]. Hãy lấy 7,2 rồi đếm.

::: example ex:cel-few-protons (Bao nhiêu proton tự do làm nên một pH?)
Ở pH 7,2, trong 0,9 fL bên trong màng có bao nhiêu $\ce{H+}$ tự do? Còn ở pH 7,8? Như mọi khi, $\ce{H+}$ trong nước là cách viết cho một proton mà vài phân tử nước đang giữ.

*Lời giải.* Ở pH 7,2, nồng độ là $10^{-7{,}2} = 6{,}3 \times 10^{-8}$ mol/L.
$$ N = \qty{6.3}{} \times 10^{-8} \times \qty{0.9}{} \times 10^{-15} \times \qty{6.02}{} \times 10^{23} = 34. $$
Ở pH 7,8, nồng độ nhỏ hơn bốn lần, và số proton là 9.

*Kiểm tra.* Theo quy tắc ở trên, 63 nmol/L trong 1 fL là khoảng $63 \times 0{,}6 = 38$ phân tử, và 0,9 của số ấy là 34.
:::

Ba mươi tư. Đếm trên ngón tay và ngón chân hai lượt là đủ. Một phân tử acetic acid (axit axetic) nhả proton ra thì tưởng như đưa con số lên 35 và làm pH xê dịch. Vậy chỉ một chút acid cũng phải làm hỏng cả tế bào (@fig:cel-34).

::: figure fig:cel-34 {fig=b1-01-thirty-four-protons width=1}
Bên trái là tất cả proton tự do của tế bào ở pH 7,2: có 34 cái. Bên phải là một góc nhỏ của tế bào. Mỗi nhóm có thể nhận hoặc nhả một proton là một vòng tròn, và vòng có chấm đang giữ proton của mình. Ứng với một proton tự do có nhiều trăm nghìn nhóm như thế.
:::

Thế mà không phải vậy, và bạn đã biết lí do từ Tập P2. Các proton tự do chỉ là tiền lẻ của một người giàu. Phosphate, mạch bên của các protein và nhiều phân tử nhỏ giữ proton rồi lại nhả ra: chúng là một *hệ đệm*. Tế bào nhận thêm được bao nhiêu? Muốn pH đổi trọn một đơn vị, phải đưa vào 10 đến 100 mmol acid cho mỗi lít tế bào [@bionumbersph2026]. Trong tế bào của chúng ta, đó là 5 đến 54 *triệu* proton, trong khi các proton tự do chỉ ghi nhận $34 \to 340$. Vậy cứ thêm một proton tự do thì có khoảng 20 000 đến 200 000 proton khác biến mất vào hệ đệm.

Thế thì trong tế bào, pH đo cái gì? Nó không đo một kho hàng. Nó đo xem mọi nhóm sẵn sàng nhả proton đến mức nào. Mỗi cái trong số 34 chỉ tự do trong chốc lát, rồi một nhóm giữ lấy nó và một nhóm khác thả một cái ra. Lúc này có thể có 28 proton tự do, lúc sau có 40. Nếu chúng đến và đi ngẫu nhiên, thì một số đếm quanh 34 dao động chừng căn bậc hai của nó, khoảng 6. Nếu bạn tính pH từ một bức ảnh chụp trong khoảnh khắc, nó sẽ nhảy gần 0,1. Thứ đứng vững là trung bình, và trung bình ấy được giữ nhờ hàng triệu proton mà bạn không thấy (@fig:cel-ph).

::: figure fig:cel-ph {fig=b1-01-ph-by-the-count width=1}
Các proton tự do trong tế bào ở pH 7,2, 7,5 và 7,8: 34, 17 và 9. pH tăng 0,3 thì số ấy còn một nửa. Các phân tử của hệ đệm không được vẽ. Nếu vẽ thì sẽ có hàng triệu chấm.
:::

Đây là lần đầu bạn gặp một kiểu mẫu sẽ còn trở lại trong tập này. *Một số nhỏ thì tự do, còn một số lớn đang bị giữ thì đứng ra bảo đảm cho nó.* Oxygen trong máu hoạt động như thế (Chương 6), và một ion kim loại mà enzyme cần cũng vậy.

::: check chk:one-molecule-in-a-cell
1. Trong @fig:cel-check-hundred, mỗi hàng có số bản sao, thể tích và nồng độ. Ở hàng nào nồng độ không khớp?
2. Một protein có 2000 bản sao trong một vi khuẩn 1 fL. Hãy cho biết nồng độ của nó mà không dùng máy tính, theo quy tắc của phần này.
3. pH trong tế bào tăng từ 7,2 lên 7,5. Số proton tự do thay đổi thế nào?
4. Một người bạn nói: "Tế bào chỉ có 34 proton, nên một phân tử acid ắt phải làm pH thay đổi." Người bạn ấy quên điều gì?
:::

::: figure fig:cel-check-hundred {fig=b1-01-check-hundred-copies width=0.9}
Cho câu kiểm tra 1. Ba hàng khớp và một hàng thì không.
:::
