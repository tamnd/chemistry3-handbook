---
title: Đập vỡ lần nữa
source: content/A3-instrumental-analysis/10-mass-spectrometers/05-break-it-again.md
source_hash: e124609b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chọn, đập vỡ, chọn {#sec:msp-three-sets}

Đặt ba bộ thanh nối tiếp nhau. Bộ thứ nhất chỉ cho một $m/z$ đi qua, chẳng hạn 195. Trong bộ thứ hai có một ít khí, do người ta cố ý cho vào. Bộ này chỉ có điện áp dao động, nên nó dẫn mọi ion và không phân loại ion nào (@sec:msp-tip). Ở đây các ion va vào phân tử khí và vỡ ra. Bộ thứ ba lại là một lần chọn: nó chỉ cho một trong các mảnh đi qua, chẳng hạn 138.

::: figure fig:msp-three-sets-of-rods {fig=a3-10-three-sets-of-rods width=1}
Chọn, đập vỡ, chọn. Bộ thứ nhất cho 195 đi qua, dù nó tên là gì. Ở giữa, các ion vỡ ra khi va vào phân tử khí. Bộ cuối chỉ cho mảnh 138 đi qua.
:::

Chất khí ở giữa là nitơ, argon hoặc helium, ở khoảng một phần mười pascal [@wikipediaquadrupole2026]. Hãy nhìn lại @fig:msp-mean-way-against-pressure. Ở áp suất ấy, quãng đường tự do trung bình là vài xentimét. Vậy trong một buồng dài 10 hay 20 cm, mỗi ion va chạm vài lần, còn trong các bộ thanh phía trước và phía sau thì hầu như không va chạm.

Khi caffeine bị đập vỡ thì cái gì đi ra? Ba bản ghi cho thấy điều đó, với một cú đẩy nhẹ, một cú trung bình và một cú mạnh vào chất khí.

::: figure fig:msp-caffeine-breaks {fig=a3-10-caffeine-breaks width=1}
Ion của caffeine mang proton ở ba năng lượng va chạm (giá trị danh nghĩa 30, 60 và 90 phần trăm). Số liệu đo thật: Eawag, các bản ghi EA030303, EA030305 và EA030307 của MassBank, CC BY; chúng tôi vẽ lại các vạch từ danh sách. Vạch cao nhất của mỗi bản ghi được đặt bằng 100.
:::

Với cú đẩy nhẹ, phần lớn ion còn nguyên. Với cú trung bình, vạch cao nhất là 138,07. Với cú mạnh, 195 đã biến mất và các mảnh nhỏ tăng lên. Đó là cách để chọn: cú trung bình cho cặp 195 và 138, và cú mạnh hơn nếu bạn muốn có cả các mảnh nhỏ.

::: example ex:msp-two-steps (Cái gì đã rời đi?)
Trong bản ghi trung bình có 195,0877; 138,0662 và 110,0712. Ở mỗi bước, những nguyên tử nào đã rời đi?

*Bước thứ nhất.* $195{,}0877 - 138{,}0662 = 57{,}0215$. Phần $\ce{C2H3NO}$ có $24 + 3{,}0235 + 14{,}0031 + 15{,}9949 = 57{,}0215$. Cả bốn chữ số thập phân đều khớp.

*Bước thứ hai.* $138{,}0662 - 110{,}0712 = 27{,}9950$. Công thức $\ce{CO}$ có 27,9949. Hai công thức khác ứng với 28 ở @sec:frg-28 là $\ce{C2H4}$ với 28,0313 và $\ce{N2}$ với 28,0061. Chúng bị loại.

*Điều này cho biết gì?* Các khối lượng cho biết cái gì đã rời đi. Còn việc 110 đến từ 138, chứ không đến thẳng từ 195, thì ở đây chỉ là phỏng đoán. Muốn kiểm tra, người ta phải chọn 138 ở bộ thứ nhất và xem 110 có đi ra không.
:::

::: figure fig:msp-pieces-of-caffeine {fig=a3-10-pieces-of-caffeine width=1}
Caffeine và những phần khớp với các mảnh trung hoà bị mất, gọi tắt là các mất mát. Phần được đánh dấu trên vòng có các nguyên tử của mất mát thứ nhất, và cạnh nó là nhóm CO của mất mát thứ hai. Các khối lượng cho biết đó là những nguyên tử gì; còn đó là những nguyên tử nào trong vòng thì không suy ra được từ chúng.
:::

## Một cặp khối lượng {#sec:msp-pair}

Bây giờ giữ cố định cả hai lần chọn: 195 ở bộ thứ nhất, 138 ở bộ cuối. Đầu dò chỉ thấy những ion vừa có 195 *vừa* cho ra một mảnh 138. Hai con số đi với nhau được gọi là một cặp. (Trong phòng thí nghiệm người ta gọi là *transition*, nghĩa là một bước chuyển.)

Tín hiệu thay đổi thế nào? Nó nhỏ đi. Không phải ion nào cũng vỡ theo cách này, và một số bị mất trong buồng va chạm. Nhưng nền nhỏ đi nhiều hơn hẳn. Trong một cốc trà có hàng trăm chất, và một số chất có một ion ở 195. Ít chất trong số đó lại có thêm một mảnh ở 138.

::: figure fig:msp-quiet-ground {fig=a3-10-quiet-ground width=1}
Một cốc trà, hai cách nhìn, một mô hình. Phía trên theo dõi một khối lượng, phía dưới theo dõi một cặp khối lượng. Pic của cặp nhỏ đi năm lần, còn độ run của nền nhỏ đi năm mươi lần.
:::

Chương 3 đã dạy bạn con số nào là quan trọng. Với một khối lượng, pic cao 10 000 và nền run 250. Tỉ số là 40 trên 1. Với cặp khối lượng là 2000 trên 5, tức là 400 trên 1. Một tín hiệu nhỏ hơn đã cho một phép đo tốt hơn. *Bạn có thể thắng nhờ bỏ bớt đi.*

Một cặp thứ hai làm cho một chất khác càng khó lọt qua. Caffeine cũng cho 195 và 110. Trong bản ghi trung bình, vạch ở 110 bằng 11 phần trăm vạch ở 138, và với cùng cách đặt máy thì caffeine tinh khiết lại cho đúng tỉ số ấy. Nếu một mẫu cho thấy cả hai cặp, vào đúng thời gian và với đúng tỉ số, thì một thứ không phải caffeine phải có khối lượng của caffeine, hai mảnh của nó, tỉ số của hai mảnh ấy, và cả cách nó đi qua cột.

Một chất như thế có thể tồn tại. Chúng ta không có bằng chứng rằng nó không tồn tại. Nhưng bạn nói được nó phải như thế nào, và điều đó hơn hẳn câu "máy nói là caffeine".

## Người anh em sinh đôi mang nguyên tử nặng {#sec:msp-twin}

Còn lại một rắc rối, và nó khá hiểm. Cho cùng một lượng caffeine vào nước tinh khiết và vào một cốc trà. Tín hiệu của cốc trà có thể chỉ còn một nửa. Các thanh không có lỗi gì. Rắc rối nằm ở chỗ phun. Mỗi giọt chỉ có một điện tích nhất định và một bề mặt nhất định. Khi nhiều chất khác cũng muốn cả hai thứ ấy, caffeine được phần ít hơn, và ít ion của nó rời khỏi giọt hơn.

Bạn đã biết điều này dưới cái tên ảnh hưởng của nền mẫu (@def:cal-matrix-effect), và bạn đã biết một cách chữa: thêm vào những phần đã biết. Với loại nguồn này có một cách tốt hơn. Lấy caffeine có ba nguyên tử carbon là ¹³C. Với cái cột và với giọt nước, đó vẫn là cùng một phân tử. Nó ra khỏi cột vào cùng thời điểm, và nó cũng bị nuốt mất theo cùng một cách. Nhưng nó nặng hơn 3,010 u, và các thanh phân biệt được hai loại.

::: figure fig:msp-twin-with-heavy-atoms {fig=a3-10-twin-with-heavy-atoms width=1}
Caffeine và người anh em sinh đôi của nó. Ở người anh em, nguyên tử carbon của ba nhóm methyl là ¹³C (được đánh dấu). Khi mang một proton, chúng có 195,0877 và 198,0977.
:::

Thêm một lượng đã biết của người anh em sinh đôi vào mỗi mẫu *trước khi* làm bất cứ việc gì khác. Sau đó hãy nhìn tỉ số của hai tín hiệu, chứ không nhìn riêng một tín hiệu nữa.

::: figure fig:msp-signal-swallowed {fig=a3-10-signal-swallowed width=1}
Cùng một lượng caffeine trong nước và trong trà, một mô hình. Trong trà, cả hai tín hiệu giảm còn 40 phần trăm. Tỉ số thì giữ nguyên.
:::

::: example ex:msp-ratio-to-the-twin (Đọc một tín hiệu bị nuốt bớt)
Một mô hình: mỗi mẫu nhận 0,80 mg/L người anh em sinh đôi. Trong nước có 1,00 mg/L caffeine, hai tín hiệu là 10 000 và 8000. Trong một mẫu trà pha loãng, chúng là 4600 và 3200. Trong đó có bao nhiêu caffeine?

*Trước hết là thang đo.* Trong nước, tỉ số của hai tín hiệu là $10\,000/8000 = 1{,}25$, và tỉ số của hai lượng là $1{,}00/0{,}80 = 1{,}25$. Vậy với cùng một lượng, hai phân tử cho cùng một tín hiệu.

*Rồi đến trà.* $4600/3200 = 1{,}44$, và $1{,}44 \times 0{,}80 = 1{,}15$ mg/L.

*Không có người anh em sinh đôi* thì bạn đọc ra $4600/10\,000 = 0{,}46$ mg/L, và bạn không bao giờ biết là sai.
:::

::: check chk:msp-pair
Dùng @fig:msp-check-what-a-pair-proves. Với mỗi câu trong bốn câu, hãy nói câu ấy đúng, đi quá xa, hay sai.
:::

::: figure fig:msp-check-what-a-pair-proves {fig=a3-10-check-what-a-pair-proves width=1}
Dùng cho @chk:msp-pair. Bốn câu trong một bản báo cáo của phòng thí nghiệm.
:::

**Nếu không có chất ấy.** Người anh em sinh đôi cần một câu hỏi của riêng nó. Một lọ caffeine "nặng" bao giờ cũng lẫn một ít caffeine nhẹ. Vì thế một mẫu nước chỉ có người anh em sinh đôi và không có gì khác vẫn cho một tín hiệu nhỏ ở 195 và 138. Đó là một mẫu trắng, và nó phải có trong kế hoạch. Còn theo chiều ngược lại: có phần nào của ngọn đồi nặng đến từ chính caffeine không? Trong caffeine tự nhiên có vài nguyên tử nặng: một ¹³C hoặc ¹⁵N, thỉnh thoảng một ¹⁸O. Phân tử nặng hơn tổng cộng ba đơn vị thì hiếm, khoảng 6 trên mỗi 10 000 phân tử nhẹ. Vậy 195 hầu như không làm phiền 198. Với một đơn vị thì sẽ là 10 trên mỗi 100. Vì thế người anh em sinh đôi có *ba* nguyên tử nặng chứ không phải một.
