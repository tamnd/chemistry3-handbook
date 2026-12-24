---
title: Trên nó có mấy hydrogen?
source: content/A2-structure-determination-by-spectroscopy/06-quiet-carbons/04-how-many-hydrogens-on-it.md
source_hash: f251392f
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vạch có chỗ của nó, và bây giờ chúng ta biết đếm các vạch. Một vạch có nói được trên carbon của nó có bao nhiêu nguyên tử hydrogen không? Được, nếu có ai hỏi các nguyên tử hydrogen trước.

## Một lời nhắn được chuyển tay {#sec:cnm-handed-over}

Mẹo là đẩy các proton rồi lắng nghe carbon. Một proton và $\ce{^{13}C}$ mà nó ngồi lên cảm thấy nhau qua liên kết. Với vài cú đẩy đúng lúc, các proton trao cho carbon phần trật tự lớn hơn của mình, và carbon ngân lên. Thí nghiệm này có một cái tên dài, *distortionless enhancement by polarization transfer*. Ai cũng gọi là DEPT [@wikipediacarbonnmr2026].

Từ đó có ngay hai điều. Carbon không có hydrogen thì không nhận được lời nhắn, nên nó im lặng. Đây là nghĩa thứ hai của tên chương: đó là những *carbon im lặng*, và chúng chỉ im lặng trong thí nghiệm này. Còn dấu của câu trả lời thì tuỳ có bao nhiêu proton đã trao đi thứ gì đó. Cú đẩy cuối cùng lên các proton có thể mạnh nhẹ khác nhau, và người ta gọi độ mạnh ấy bằng một góc. Bạn sẽ gặp hai góc sau:

| Phổ | $\ce{CH3}$ | $\ce{CH2}$ | $\ce{CH}$ | C không có H |
| --- | --- | --- | --- | --- |
| mọi nguyên tử carbon | lên | lên | lên | lên |
| DEPT-90 | biến mất | biến mất | lên | biến mất |
| DEPT-135 | lên | **xuống** | lên | biến mất |

::: definition def:cnm-dept (DEPT) {lean="none: tên của một thí nghiệm và cách đọc nó"}
**DEPT** là một cặp phổ carbon trong đó các proton khởi đầu tín hiệu. DEPT-90 chỉ cho thấy $\ce{CH}$. DEPT-135 cho thấy $\ce{CH}$ và $\ce{CH3}$ hướng lên, còn $\ce{CH2}$ hướng xuống. Carbon không có hydrogen vắng mặt trong cả hai phổ.
:::

Ở đây chúng tôi không suy ra các góc. Tập P15 có lí thuyết về các cú đẩy. Để đọc phổ, bạn chỉ cần cái bảng, và sau ba hồ sơ là bạn thuộc nó.

Dùng bảng như thế nào? Đặt ba phổ cái này dưới cái kia, rồi hỏi từng vạch, từ trái sang phải:

1. Vạch có biến mất trong DEPT-135 không? Nếu có thì trên carbon này không có hydrogen.
2. Vạch có hướng xuống trong DEPT-135 không? Nếu có thì đó là $\ce{CH2}$.
3. Vạch có hướng lên trong DEPT-135 *và* có mặt trong DEPT-90 không? Nếu có thì đó là $\ce{CH}$.
4. Vạch có hướng lên trong DEPT-135 và biến mất trong DEPT-90 không? Nếu có thì đó là $\ce{CH3}$.

## Mười vạch, mười câu trả lời {#sec:cnm-linalool}

Hãy thử với một hồ sơ thật. Linalool, 3,7-dimethylocta-1,6-dien-3-ol, là một phần của mùi hoa oải hương. Công thức của nó là $\ce{C10H18O}$. Nó không có gương, và phổ carbon của nó có mười vạch (@fig:cnm-dept-traces). Hai $\ce{CH3}$ trên liên kết đôi trông như một cặp, nhưng liên kết đôi thì không quay. Một nhóm luôn đứng về phía mạch dài, nhóm kia luôn đứng về phía nguyên tử hydrogen. Vậy chúng là hai loại.

::: figure fig:cnm-dept-traces {fig=a2-06-dept-three-traces width=1}
Linalool được hỏi ba lần: mọi nguyên tử carbon, chỉ CH, và lên hay xuống. Vạch màu xám của dung môi không có hydrogen trên carbon của nó, nên nó cũng biến mất. Số đo: bản ghi 1138 của BMRB, do Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson và John Markley làm, 500 MHz, trong CDCl₃; chúng tôi lấy từng bước 0,1 ppm và cắt ngọn của dung môi.
:::

::: example ex:cnm-dept (Nguyên tử hydrogen không ai báo cáo)
*Câu hỏi.* Hồ sơ của linalool nói gì về các nguyên tử hydrogen của nó?

*Cách làm.* Đi từng vạch một. Ở 145,00 và 124,28, cả hai phổ DEPT đều hướng lên: hai $\ce{CH}$. Ở 111,70; 42,00 và 22,79, các vạch hướng xuống: ba $\ce{CH2}$. Ở 27,89; 25,72 và 17,71, các vạch hướng lên và biến mất trong DEPT-90: ba $\ce{CH3}$. Các vạch ở 132,01 và 73,51 biến mất trong cả hai: hai nguyên tử carbon không có hydrogen.

*Đếm.* $2 \times 1 + 3 \times 2 + 3 \times 3 + 2 \times 0 = 17$ nguyên tử hydrogen trên carbon.

*So sánh.* Công thức có 18. Còn thừa một, và trong phân tử này nó chỉ có thể ngồi trên nguyên tử oxygen.

*Trả lời.* Phân tử có một nhóm OH. Không vạch nào trong hồ sơ nói "OH". Chính phép cộng đã nói ra.
:::

::: figure fig:cnm-left-over {fig=a2-06-hydrogens-left-over width=1}
Sổ tính các nguyên tử hydrogen của linalool. Trên carbon có 17, công thức có 18, và còn một nguyên tử cho oxygen.
:::

Cuốn sổ nhỏ này dùng được với mọi hồ sơ có DEPT và có công thức. Nguyên tử hydrogen trên O và N là những nguyên tử mà carbon không báo cáo được. Nhưng hãy cẩn thận ở một bước: DEPT đếm cho từng *vạch*, còn bạn phải đếm cho từng *nguyên tử*. Một vạch ứng với hai $\ce{CH}$ thì có hai nguyên tử hydrogen ở trong.

Hãy nhìn lại vạch ở 73,51. Vùng nói: carbon có một liên kết với oxygen. DEPT nói: trên nó không có hydrogen. Gộp lại: OH ngồi trên một carbon có ba láng giềng carbon. Bạn vừa dựng được một mẩu của phân tử từ hai manh mối, và không manh mối nào một mình làm được việc ấy.

Bạn có thể đi qua ba phổ từng bước một trong @fig:cnm-dept-switch.

::: figure fig:cnm-dept-switch {fig=a2-06-dept-switch interactive=dept-switch width=1}
Vẫn mười vạch ấy, mỗi vạch có một dấu: vòng tròn rỗng cho CH₃, tam giác chỉ xuống cho CH₂, hình tròn đặc cho CH và dấu chéo cho carbon không có hydrogen. Trong bản web, bạn chuyển được từ phổ này sang phổ kế tiếp và tự đặt các dấu. Vẽ từ danh sách của bản ghi 1138 của BMRB, với các tên người như ở @fig:cnm-dept-traces.
:::

## Khi máy lệch đi một chút {#sec:cnm-leaks}

Trong giáo trình, các vạch ở DEPT-90 hoặc có hoặc không. Trong phổ đo được của linalool, có những phần sót nhỏ ở 111,7; 42,0 và 22,8, cao bằng khoảng một phần năm hai vạch thật. Chúng thuộc về ba $\ce{CH2}$. Quy tắc sai chăng?

Quy tắc dành cho một cú đẩy có độ mạnh đúng y như cần và một lần chờ dài đúng y như cần. Độ dài đúng ấy không như nhau cho mọi liên kết giữa C và H, nên thiết bị dùng một giá trị trung bình. Vì vậy, có một phần sót nhỏ là điều dễ đoán. Cách thoát ra thì dễ: so với DEPT-135. Ở đó ba vạch này hướng xuống, và chỉ $\ce{CH2}$ mới làm được như vậy. Hai phổ nói khớp nhau đáng giá hơn một phổ có cái nền sạch.

::: check chk:cnm-dept
@fig:cnm-check-dept có danh sách của một alcohol $\ce{C5H12O}$ trong ba phổ.

1. Hãy cho biết số nguyên tử hydrogen của từng vạch trong bốn vạch.
2. Phân tử có năm nguyên tử carbon. Vạch nào ứng với hai nguyên tử? Hãy dùng phép đếm nguyên tử hydrogen để tìm ra.
3. OH ngồi trên carbon nào: trên một $\ce{CH2}$, một $\ce{CH}$ hay một carbon không có hydrogen?
4. Hãy vẽ phân tử.
:::

::: figure fig:cnm-check-dept {fig=a2-06-check-dept width=1}
Cho bài tự kiểm tra. Bốn vạch của một alcohol. Các độ chuyển dịch là số đo lấy từ một danh sách mở [@pubchem3methyl1butanol2026]. Chúng tôi vẽ ba phổ theo quy tắc, mọi vạch cùng một chiều cao.
:::
