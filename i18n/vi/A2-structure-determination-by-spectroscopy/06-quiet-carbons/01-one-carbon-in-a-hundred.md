---
title: Một carbon trong một trăm
source: content/A2-structure-determination-by-spectroscopy/06-quiet-carbons/01-one-carbon-in-a-hundred.md
source_hash: b62d538b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hạt nhân nằm ở giữa nguyên tử, và trong phần lớn hoá học chẳng ai hỏi nó điều gì. Nó nặng, nó bé tí, và các electron làm hết mọi việc. Trong chương này nó là nhân chứng.

## Một nam châm nhỏ ở giữa {#sec:cnm-small-magnet}

Bạn biết rằng electron có spin, và spin biến electron thành một nam châm nhỏ. Một số hạt nhân cũng có spin. Proton có spin, và spin ấy cùng kiểu với spin của electron: trong từ trường có hai cách đứng. Hạt nhân $\ce{^{13}C}$ có spin y như vậy. Hạt nhân $\ce{^{12}C}$ không có spin, nên nam châm không tìm thấy gì ở nó để bám vào [@wikipediacarbonnmr2026]. Đây là kiểu im lặng thứ nhất. Chín mươi chín trong một trăm nguyên tử carbon không bao giờ trả lời được, và đó không phải là lỗi của ai.

Còn nguyên tử trả lời được thì sao? Trong trí tưởng tượng, bạn cho nó vào một từ trường mạnh. Nó có thể đứng *theo* từ trường hoặc *ngược* từ trường, như @fig:cnm-needle cho thấy. Đứng ngược tốn thêm một ít năng lượng. Phần chênh lệch là khoảng cách $\Delta E$, và ánh sáng có đúng tần số thì nâng được hạt nhân qua khoảng cách ấy:
$$ \Delta E = h\nu, \qquad \nu = \gamma' B. $$ {#eq:cnm-gap}
Ở đây $B$ là từ trường tính bằng tesla, còn $\gamma'$ là một số riêng của từng hạt nhân. Với proton, số này là 42,6 MHz cho mỗi tesla, và với $\ce{^{13}C}$ nó bằng một phần tư, 10,7 MHz cho mỗi tesla [@wikipediagyromagnetic2026; @wikipediacarbonnmr2026]. Trong sách, bạn hay gặp $\gamma = 2\pi\gamma'$ thay cho nó.

::: figure fig:cnm-needle {fig=a2-06-needle-in-a-field width=1}
Hai cách đứng, và khoảng cách giữa chúng. Từ trường càng mạnh, khoảng cách càng rộng. Các mũi tên là hình vẽ cho spin một phần hai. Chưa ai nhìn thấy hạt nhân dưới dạng một mũi tên.
:::

Trong một thiết bị hay gặp, từ trường là 9,40 T. Ở đó các proton trả lời ở 400,2 MHz, còn các hạt nhân carbon ở 100,6 MHz. Cả hai đều là sóng vô tuyến. Một đài phát nhạc cũng phát ở khoảng 100 MHz, và vì thế cuộn dây và dây cáp của thiết bị này có lớp vỏ chắn sóng.

::: figure fig:cnm-gap-grows {fig=a2-06-gap-grows width=1}
Tần số của khoảng cách theo từ trường, cho proton và cho carbon. Cả hai đường đều thẳng và đi qua điểm 0. Ở từ trường nào thì tần số của carbon cũng bằng một phần tư tần số của proton. Tính từ @eq:cnm-gap.
:::

Khoảng cách này nhỏ. Nhỏ đến mức nào? Hãy so nó với phần năng lượng mà nhiệt cho và lấy suốt ngày ở nhiệt độ phòng. Phần năng lượng ấy lớn hơn khoảng 15 000 lần đối với proton, và 60 000 lần đối với carbon. Vì vậy số hạt nhân đứng ngược từ trường gần bằng số hạt nhân đứng theo.

::: example ex:cnm-few-spins (Ba mươi hai phần triệu)
*Câu hỏi.* Một triệu proton đứng trong từ trường 9,40 T ở 298 K. Số proton đứng theo từ trường nhiều hơn số đứng ngược bao nhiêu?

*Cách làm.* Hai số này theo quy tắc Boltzmann (Tập P1 nêu tên quy tắc, và Tập P5 sẽ giải thích nó): tỉ số của chúng là $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$. Với proton, $\Delta E = h\nu = \qty{6.626e-34}{J.s} \times \qty{4.002e8}{s^{-1}} = \qty{2.65e-25}{J}$, và $k_\mathrm{B}T = \qty{4.11e-21}{J}$. Thương của chúng là $6{,}45 \times 10^{-5}$. Với một số nhỏ như vậy, phần dư bằng một nửa: $3{,}2 \times 10^{-5}$.

*Trả lời.* 32 trong một triệu. Với $\ce{^{13}C}$, khoảng cách bằng một phần tư, nên phần dư là 8 trong một triệu.

*Điều đó nghĩa là gì.* Chỉ phần dư này cho tín hiệu. Những hạt nhân còn lại triệt tiêu nhau từng cặp. Vì thế phương pháp này cần một nam châm mạnh và lòng kiên nhẫn, và vì thế người ta xin vài miligam, trong khi máy đo phổ khối lượng chỉ cần một vết.
:::

## Đẩy một cái, rồi lắng nghe {#sec:cnm-push}

Hỏi một hạt nhân bằng cách nào? Những thiết bị đầu tiên đi chậm qua từng tần số và ghi lại chỗ nào có thứ gì bị nuốt mất. Thiết bị ngày nay làm cách khác (@fig:cnm-push). Nó phát một cú đẩy ngắn bằng sóng vô tuyến, trong đó có cùng lúc mọi tần số của cả vùng. Cú đẩy làm các nam châm nhỏ nghiêng khỏi trạng thái nghỉ. Rồi máy phát im lặng, và cuộn dây lắng nghe. Các hạt nhân quay quanh hướng của từ trường, mỗi loại với tần số riêng của mình, và cùng nhau tạo ra trong cuộn dây một điện áp yếu tắt dần [@wikipedianmr2026].

::: figure fig:cnm-push {fig=a2-06-push-and-listen width=1}
Bốn bức hình: cú đẩy, tiếng ngân, máy tính, các vạch. Tiếng ngân có hai tần số, và phổ có hai vạch. Tính cho hai tần số tự đặt.
:::

Thứ mà cuộn dây nghe được giống tiếng một cái chuông vừa bị gõ, hay một hợp âm trên đàn piano. Mọi nốt vang lên cùng một lúc. Máy tính tách hợp âm ra và cho biết trong đó có những nốt nào. Bước này là một phép tính có tên, phép biến đổi Fourier (@eq:wav-fourier). Danh sách các nốt, vẽ thành các vạch, là điều mà chương này nói đến.

::: definition def:cnm-nmr-spectrum (Phổ NMR) {lean="none: một từ chỉ kết quả của phép đo"}
**Phổ NMR** cho biết các hạt nhân của một mẫu trong từ trường trả lời mạnh đến đâu ở từng tần số. NMR là viết tắt của *nuclear magnetic resonance*, cộng hưởng từ hạt nhân.
:::

Đây là cỗ máy trong năm câu. Một nam châm mạnh tạo ra một khoảng cách nhỏ giữa hai cách đứng của hạt nhân. Một cú đẩy bằng sóng vô tuyến làm xáo động mọi hạt nhân $\ce{^{13}C}$ trong một lúc. Một cuộn dây nghe chúng ngân. Một máy tính tách âm thanh ra thành các tần số. Mỗi loại hạt nhân cho một vạch ở chỗ riêng của mình.

Với carbon, một cú đẩy là chưa đủ. Với cùng số phân tử, carbon tự nhiên trả lời yếu hơn proton vài nghìn lần [@wikipediacarbonnmr2026]. Vì vậy thiết bị đẩy rồi nghe, lặp đi lặp lại, và cộng dồn những gì nghe được. Tín hiệu tăng theo số lần đẩy $n$. Nhiễu thì lần này lên, lần sau xuống, và chỉ tăng theo $\sqrt n$. Vậy tỉ số giữa tín hiệu và nhiễu tăng nhiều nhất là theo $\sqrt n$ [@wikipediasignalaveraging2026]. Một trăm cú đẩy làm cho tỉ số ấy tốt lên mười lần. Vì thế đo một phổ carbon có khi mất cả đêm.

Thiết bị này trông ra sao, và vì sao có một đường kẻ trên sàn quanh nó? Trang @lab:cnm-magnet đưa bạn vào căn phòng ấy.

## Vì sao hiếm lại có ích {#sec:cnm-rare}

Một phần trăm là chuyện phiền cho tín hiệu. Nhưng khi đọc phổ thì đó là một món quà. Hai láng giềng cùng là nam châm thì quấy rầy nhau: mỗi vạch khi ấy tách thành một cái lược có nhiều vạch. Cái lược này là vụ án của Chương 8. Nhưng hai $\ce{^{13}C}$ hầu như không bao giờ là láng giềng (@fig:cnm-rare). Hãy xét hai nguyên tử carbon nắm tay nhau. Xác suất để nguyên tử thứ nhất là $\ce{^{13}C}$ bằng 0,0107, và nguyên tử thứ hai cũng vậy. Để cả hai đều là $\ce{^{13}C}$ thì xác suất là $0{,}0107^2 = 1{,}1 \times 10^{-4}$, khoảng một cặp trong chín nghìn cặp. Vậy gần như $\ce{^{13}C}$ nào cũng chỉ có carbon im lặng quanh mình, và nó cho một vạch gọn gàng.

::: figure fig:cnm-rare {fig=a2-06-two-neighbours-rare width=1}
Một trăm phân tử, mỗi phân tử có hai nguyên tử carbon, và người tô màu là sự ngẫu nhiên. Chấm đậm là $\ce{^{13}C}$. Ở đây bạn tìm thấy nó trong hai phân tử, và không phân tử nào có hai chấm đậm. Mô phỏng, với 1,07 % cho mỗi nguyên tử.
:::

Các nguyên tử hydrogen trên một carbon cũng làm vạch của carbon ấy tách ra, vì gần như mọi proton đều là nam châm. Để tránh chuyện đó, thiết bị có một máy phát thứ hai. Trong lúc nghe carbon, nó giữ cho mọi proton bận rộn bằng sóng vô tuyến có tần số *của proton*, và các cái lược chập lại thành từng vạch đơn [@wikipediacarbonnmr2026]. Mọi phổ carbon trong chương này được đo như vậy. Nên mỗi vạch ở đây chỉ có một cái răng, và bạn đếm được. Có một lời cảnh báo đi kèm: máy phát thứ hai chỉ dành cho proton. Carbon ở cạnh fluorine vẫn giữ cái lược của mình, và khi ấy phép đếm sai.

Như vậy có phải một phân tử mười nguyên tử carbon chỉ cho một vạch, vạch của $\ce{^{13}C}$ duy nhất trong nó? Không, vì trong ống không phải chỉ có một phân tử. Trong đó có chừng $10^{19}$ phân tử. Ở phân tử này, $\ce{^{13}C}$ ngồi ở chỗ thứ nhất, ở phân tử khác thì ở chỗ thứ năm. Cùng nhau, chúng nói thay cho cả mười chỗ.

::: check chk:cnm-who-answers
@fig:cnm-check-who có sáu hạt nhân với spin của chúng.

1. Hạt nhân nào trả lời được trong nam châm, và hạt nhân nào im lặng?
2. Một chất chỉ có $\ce{^{12}C}$, $\ce{^{16}O}$ và $\ce{^{1}H}$. Phổ carbon của nó trông ra sao?
3. Có người nói: "Phổ carbon chỉ cho thấy một phần trăm số phân tử, vậy 99 % còn lại có thể là thứ khác." Bạn trả lời thế nào?
:::

::: figure fig:cnm-check-who {fig=a2-06-check-who-answers width=1}
Cho bài tự kiểm tra. Sáu hạt nhân với spin tính theo đơn vị $h/2\pi$. Số 0 nghĩa là không có nam châm.
:::
