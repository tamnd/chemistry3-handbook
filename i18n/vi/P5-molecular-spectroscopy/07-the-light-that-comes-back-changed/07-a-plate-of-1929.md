---
title: Một tấm kính ảnh năm 1929
source: content/P5-molecular-spectroscopy/07-the-light-that-comes-back-changed/07-a-plate-of-1929.md
source_hash: 41859400
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Một chương trình đã đo bức hình in cho chúng tôi. Chưa có người nào so các con số của nó với bài báo, và chưa bạn đọc nào làm bài thực hành này.

## Câu hỏi

Năm 1929, Franco Rasetti in hình của hai tấm kính ảnh, một của nitơ và một của oxygen [@rasetti1929a]. Ở hai phía của đèn là các vạch quay. Ánh đèn chói đã che mất những vạch đầu tiên, nên không ai thấy được chiếc lược bắt đầu từ $J$ nào.

Bạn có tìm ra được *các răng mang số nào*, dù những răng đầu tiên bị khuất, và rồi độ dài của cả hai liên kết không?

Hãy viết một dự đoán: Với oxygen, tôi nghĩ những chiếc răng nhìn thấy được có $J$ ______ (mọi số, chỉ số chẵn, chỉ số lẻ), và cách thử điều đó là ______.

Đây là một bài thực hành dữ liệu, vì không ai nên làm lại phép đo này. Nó cần một cái đèn tử ngoại làm hại mắt và da, và một chất khí trong một cái máy đóng kín. Các con số là đủ.

::: lab lab:ram-rasetti-1929 (Đây là những chiếc răng nào?) {kind=data data=rasetti-1929}

Bạn cần giấy kẻ ô, một cây thước và một máy tính bỏ túi. Công việc mất khoảng một giờ.

Bảng cho khoảng cách giữa hai chiếc răng của một cặp, chiếc bên trái và chiếc bên phải, tính bằng bước của bức hình của chúng tôi. Các cặp được đếm từ cặp đầu tiên nhìn thấy được. Thang được biết nhờ các vạch của sắt trên cùng tấm kính ảnh ấy [@kramida2024]: nửa khoảng cách, nhân với 1,728 cho nitơ và 1,538 cho oxygen, cho cm⁻¹.

| Cặp | Nitơ | Oxygen |
| ---: | ---: | ---: |
| 1 | 68,7 | 50,1 |
| 2 | 87,1 | 62,9 |
| 3 | 105,7 | 79,2 |
| 4 | 123,4 | 92,6 |
| 5 | 141,6 | 108,0 |
| 6 | | 122,3 |
| 7 | | 138,3 |
| 8 | | 152,0 |
| 9 | | 167,1 |
| 10 | | 183,8 |

1. **Trước hết là một dao động.** Vạch mới của nitơ đứng ở 22 374 cm⁻¹ với vạch tím của đèn, vạch này có 24 705. (Mục 1 nói 24 712. Con số ấy lấy từ bước sóng trong không khí, còn con số này đúng cho chân không.) Với vạch xanh lam, 22 938, nó đứng ở 20 598 [@rasetti1929]. Hãy tính cả hai độ dời. Chúng có khớp nhau trong phạm vi mười cm⁻¹ của tác giả không?
2. **Các bước.** Với mỗi chất khí, tính bước trung bình từ cặp này sang cặp sau: cặp cuối trừ cặp đầu, chia cho số bước.
3. **Khoảng cách đầu tiên tính bằng bước.** Chia khoảng cách đầu tiên cho bước trung bình. Bạn không cần thang cho việc này.
4. **Những số nào?** Định luật @eq:ram-turning-lines nói rằng vạch $J$ đứng ở $(J + \frac32)$ bước của chiếc lược *đầy đủ*. Nếu cứ hai chiếc răng chỉ thấy một, đó là $(J + \frac32)/2$ bước của chiếc lược mà bạn thấy. Lập một danh sách cho $J$ = 4 đến 8, và tìm $J$ của cặp đầu tiên cho cả hai chất khí.
5. **Số sóng.** Đổi mọi khoảng cách ra cm⁻¹. Vẽ chúng theo $J + \frac32$, và kẻ đường thẳng tốt nhất *đi qua điểm 0*. Độ dốc của nó là $4\tilde B$.
6. **Số sai.** Làm như thế cho oxygen với $J$ đầu tiên lớn hơn một. Bây giờ đường thẳng khớp tốt đến đâu, và nó trượt ở chỗ nào?
7. **Các độ dài.** Tính cả hai liên kết theo $R = 410{,}58/\sqrt{m_\mathrm{r}\tilde B}$, bằng pm.

:::

## Chúng tôi tìm thấy gì

Hãy làm phần của bạn trước.

*Việc 1.* Các độ dời là 2331 và 2340, lớn hơn một so với bảng của Mục 1, nơi Rasetti có 2330 và 2339. Chúng khớp nhau. Bản thân dao động là 2330.

*Việc 2 đến 4.*

| | Nitơ | Oxygen |
| --- | ---: | ---: |
| bước trung bình | 18,22 | 14,86 |
| khoảng cách đầu tiên tính bằng bước | 3,77 | 3,37 |
| định luật cho $J$ = 5 | 3,25 | **3,25** |
| định luật cho $J$ = 6 | **3,75** | 3,75 |
| định luật cho $J$ = 7 | 4,25 | 4,25 |

Chiếc răng mạnh đầu tiên của nitơ trên bản in có $J$ = 6, vậy các răng mạnh là các răng *chẵn*. Chiếc răng đầu tiên của oxygen có $J$ = 5, vậy ở đây chỉ có các răng *lẻ*. Với oxygen, 3,37 không trúng lắm. Nhưng từ nó đến 3,75 xa gấp ba lần từ nó đến 3,25.

::: figure fig:ram-lab-lines {fig=p5-07-data-lines-of-rasetti width=1}
Năm chiếc răng mạnh của nitơ, đo trên bản in, theo $J + \frac32$. Đường thẳng đi qua số 0, và độ dốc của nó cho $\tilde B$ = 1,98 cm⁻¹.
:::

*Việc 5.* Chúng tôi được $\tilde B$ = 1,977 cm⁻¹ cho nitơ, và không điểm nào cách đường thẳng quá 0,4 cm⁻¹. Với oxygen, chúng tôi được 1,433, và điểm tệ nhất cách 1,3 cm⁻¹. Rasetti có 1,975 và 1,430. (Nếu không buộc đường thẳng đi qua số 0, bạn được 1,967 và 1,426.)

::: figure fig:ram-lab-odd-even {fig=p5-07-data-odd-and-even width=1}
Mười chiếc răng của oxygen với ba bộ số khác nhau, bắt đầu từ $J = 4$, 5 và 6. Lúc nào cũng là chính các điểm ấy, chỉ dời sang bên. Với các số lẻ từ 5 trở đi, đường thẳng đi qua số 0. Với các số chẵn thì không thể.
:::

*Việc 6.* Đây là trái tim của bài thực hành. Với $J$ đầu tiên = 6, các điểm vẫn nằm trên một đường thẳng, đẹp như trước. Nhưng đường thẳng ấy không đi qua số 0. Nó trượt 5 cm⁻¹. Và nếu bạn buộc nó đi qua số 0, các điểm rời khỏi nó đến 3 cm⁻¹, ở đoạn đầu về một phía và ở đoạn cuối về phía kia.

*Việc 7.* 110,4 pm cho nitơ, và 121,3 pm cho oxygen.

**Dữ liệu nói gì.** Có thể tìm ra số của các răng dù những răng đầu tiên bị che. Chính cái đèn là một chiếc răng mà ai cũng thấy: nó đứng ở số 0. Các mức chẵn của oxygen vắng mặt.

**Điều mà dữ liệu không nói.** *Vì sao* chúng vắng mặt. Điều này liên quan đến các hạt nhân, và P6 Chương 6 có lí do. Bản in cũng không cho thấy các răng yếu của nitơ. Chúng ta biết chúng có ở đó từ bài viết của Rasetti, người có chính các tấm kính ảnh trước mặt.

**Chắc chắn đến đâu?** Một sai lệch nhỏ của thang làm đổi $\tilde B$ nhưng không làm đổi các số $J$. Vì thế bước 3 đứng trước thang. Các răng của oxygen trên bản in cực kì mờ, một hay hai bậc xám trong 255. Không một chiếc răng riêng lẻ nào chứng minh được điều gì. Mười cặp với những bước bằng nhau thì có.

**Thay đổi một điều.** Bỏ đi năm cặp cuối của oxygen. Bạn còn nói được các số là lẻ hay không? (Các bước cho 14,48 và khoảng cách đầu tiên cho 3,46, gần như ở giữa hai lời đáp. Cần đến chiếc lược dài.)
