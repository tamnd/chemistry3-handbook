---
title: Cầu thang của các tầng
source: content/T4-industrial-chemistry/06-sulfuric-acid/04-a-staircase-of-beds.md
source_hash: 83489cea
translator: agent:vi-2026-12
reviewed_by: ""
---

Khí đi vào tầng thứ nhất ở 420 °C. Theo bản đồ thì ở đó nó đi được đến 98,7 phần trăm. Nó rời tầng ấy với 65. Không ai làm sai điều gì cả. Vậy trục trặc ở đâu?

## Một tầng {#sec:cnt-one-bed}

Một tầng là một lớp hạt xúc tác, rộng bằng một căn phòng, và khí chảy xuống xuyên qua nó. Phần lớn khí ở xa thành tháp, và trong tầng không có ống nước nào. Vậy nhiệt của phản ứng ở lại trong khí, và càng phản ứng thì khí càng nóng. Trên bản đồ, điều này trông thế nào?

::: proposition prop:cnt-adiabatic-line (Đường của một tầng đoạn nhiệt) {lean="none: đây là một cân bằng năng lượng với nhiệt dung không đổi"}
Một khí có phần sulfur dioxide là $s$ và nhiệt dung mol là $c_p$. Nó chạy qua một tầng không mất nhiệt. Khi ấy nhiệt độ của nó tăng theo một đường thẳng cùng với độ chuyển hoá:
$$ T = T_\text{in} + \frac{s\,\left|\Delta H\right|}{c_p}\,(x - x_\text{in}) . $$ {#eq:cnt-adiabatic-line}
:::

::: derivation
Hãy đi theo một mol khí đến từ ngọn lửa. Nó chứa $s$ mol sulfur dioxide. Khi độ chuyển hoá tăng thêm $x - x_\text{in}$ thì có $s(x - x_\text{in})$ mol phản ứng, và chúng cho lượng nhiệt $s(x - x_\text{in})\left|\Delta H\right|$. Không có nhiệt nào đi ra, nên tất cả làm mol khí này ấm thêm $T - T_\text{in}$, và việc ấy cần $c_p(T - T_\text{in})$. Đặt hai lượng bằng nhau rồi chia cho $c_p$.

Trong phản ứng, số mol giảm đi một chút, và nhiệt dung thay đổi theo hỗn hợp và theo nhiệt độ. Chúng tôi gộp tất cả vào một số tròn, $c_p = 33$ J/(mol K). Vậy đường này là một mô hình, và là một mô hình tốt.
:::

Với khí của chúng ta, thừa số là $0{,}10\times98{\,}900/33 = 300$ K. *Cứ 10 phần trăm độ chuyển hoá thì tốn 30 K.* Cái giá này là của khí. Không chất xúc tác nào và không người thợ xây nào đổi được nó.

::: figure fig:cnt-one-bed {fig=t4-06-one-bed width=1}
Một tầng trên bản đồ. Khí bắt đầu ở 420 °C và leo theo đường của nó. Đường ấy ngả sang phải, đường cong thì đi xuống về bên phải, và chỗ chúng gặp nhau là hết.
:::

Trong @fig:cnt-one-bed, khí leo theo đường của nó và đâm vào đường cong ở 615 °C và 65 phần trăm. Ở đó nó cân bằng, và thêm bao nhiêu chất xúc tác cũng chẳng ích gì. *Khí đã tự đóng cánh cửa của mình bằng chính nhiệt của mình.*

## Các tầng và các chỗ làm mát {#sec:cnt-beds-and-coolers}

Giờ làm sao? Khí đứng trên đường cong ở 615 °C. Hãy đưa nó ra khỏi tầng và làm mát nó. Trong thiết bị làm mát không có chất xúc tác, nên độ chuyển hoá giữ nguyên, và trên bản đồ khí đi thẳng sang trái. Ở 440 °C, nó lại ở sâu dưới đường cong. Lúc này nó vào được tầng thứ hai và lại leo lên, theo một đường có cùng độ dốc.

::: figure fig:cnt-staircase {fig=t4-06-staircase width=1}
Bốn tầng và ba chỗ làm mát. Các đường nghiêng là các tầng, các đường nằm ngang là các chỗ làm mát. Ở đây mỗi tầng đi đến tận cân bằng, còn một tầng thật thì chỉ gần đến. Mọi con số đều là tính ra.
:::

::: example ex:cnt-staircase (Bốn tầng)
Khí của chúng ta đi vào ở 420 °C, và các thiết bị làm mát đưa nó về 440, 440 và 430 °C. Mỗi tầng leo đến tận đường cong.

| Tầng | Vào, °C | Ra, °C | Độ chuyển hoá ở cuối | Bậc |
| :-- | --: | --: | --: | --: |
| 1 | 420 | 615 | 65,1 % | 65,1 % |
| 2 | 440 | 516 | 90,5 % | 25,4 % |
| 3 | 440 | 459 | 96,8 % | 6,3 % |
| 4 | 430 | 434 | 98,2 % | 1,4 % |

*Kiểm tra một dòng.* Ở tầng 2, độ chuyển hoá tăng thêm 0,254. Khí ấm thêm $300\times0{,}254 = 76$ K, từ 440 lên 516 °C. Khớp.

*Nhìn lại.* Tầng đầu làm hai phần ba công việc, còn tầng cuối chỉ làm một phần bảy mươi. Nhưng hãy nhìn cột *kia*. Sau tầng 1, còn lại 35 phần trăm cho ống khói, sau tầng 4 thì chưa đến 2.
:::

Vậy các thiết bị làm mát dùng để làm gì thì đã rõ. *Thiết bị làm mát không lấy đi thứ gì của phản ứng. Nó trả lại cho phản ứng chỗ để đi tiếp.* Không có chúng, nhà máy này sẽ dừng ở 65 phần trăm, và một phần ba lưu huỳnh của nó sẽ bay vào không khí.

::: figure fig:cnt-build-the-stairs {fig=t4-06-build-the-stairs width=1 interactive=cnt-build-the-stairs}
Làm mát kiểu khác thì ra một cầu thang khác: ở đây lần nào khí cũng quay lại ở 480 °C. Các bậc vẫn cùng một kiểu, còn chỗ kết thúc thì thấp hơn. Trên màn hình, bạn chọn nhiệt độ ở trước mỗi tầng. Đây là một mô hình tính ra.
:::

Giờ bạn có thể chơi với cầu thang (@fig:cnt-build-the-stairs). Nếu chỉ làm mát khí xuống đến 480 °C thì mọi bậc sau đều kết thúc thấp hơn. Ở cuối đường, càng lạnh càng tốt. Nhưng 420 °C là cái sàn, vì ở đó chất xúc tác ngừng lại. Trong một nhà máy thật, tầng đầu còn cần nhiệt mới khởi động được, vì khí lạnh sẽ ru chất nóng chảy ngủ mất. Vậy khí nóng rời một tầng thì làm ấm khí đang đi vào. Chỗ làm mát của dòng này là chỗ làm nóng của dòng kia.

::: figure fig:cnt-check-hotter-start {fig=t4-06-check-hotter-start width=1}
Cho câu hỏi thứ hai ở dưới. Khí đi vào tầng đầu ở 450 °C chứ không phải ở 420 °C. Trong ba đường, nó đi đường nào?
:::

## Cái tháp {#sec:cnt-the-tower}

::: figure fig:cnt-tower-cut-open {fig=t4-06-tower-cut-open width=1}
Một cái tháp có bốn tầng, bổ dọc, chỉ vẽ phỏng. Sau mỗi tầng, khí rời tháp, đi qua một thiết bị làm mát rồi quay lại. Càng xuống dưới, các lớp càng dày. Kích thước không được ghi.
:::

@fig:cnt-tower-cut-open đưa cầu thang vào thép. Các tầng nằm chồng lên nhau, và các ống đi ra chỗ làm mát rồi quay vào. Lớp mỏng nằm trên cùng. Có thể bạn ngạc nhiên, vì tầng đầu làm phần lớn công việc. Nhưng nó làm việc ở chỗ nóng nhất và với nhiều dioxide nhất, và ở đó phản ứng nhanh. Tầng cuối gần như chẳng còn gì để làm, và nó làm chậm chạp trong chỗ lạnh. Nó cần nhiều chất xúc tác nhất.

Đây là một khuôn mẫu để bạn mang theo từ chương này: *một phản ứng toả nhiệt và có thể quay ngược thì được chạy thành từng bậc, với chỗ làm mát ở giữa.* Bạn đã thấy nó khi người ta làm ammonia, và bạn sẽ thấy lại nó với methanol ở Chương 12.

::: check chk:the-staircase-one
1. Trên bản đồ, một tầng là một đường nghiêng và một thiết bị làm mát là một đường nằm ngang. Một thiết bị làm nóng sẽ là gì? Còn một tầng được làm mát ngay khi nó làm việc, để nhiệt độ của nó giữ nguyên?
2. Chọn A, B hoặc C trong @fig:cnt-check-hotter-start. Độ chuyển hoá ở cuối cao hơn hay thấp hơn so với 420 °C?
3. Khí chỉ có 5 phần trăm sulfur dioxide. Cứ 10 phần trăm độ chuyển hoá thì nó ấm thêm bao nhiêu kelvin?
:::

## Sao không thêm tầng thứ năm? {#sec:cnt-fifth-bed}

Sau tầng 4, khí có 98,2 phần trăm. Thêm tầng thứ năm ở 430 °C, bạn được 98,35. Thêm mười tầng nữa, bạn được 98,37. Cầu thang đụng vào chính đường cong, và ở 430 °C đường cong đứng ở 98,4 phần trăm. Nếu nhà máy làm việc được ở 400 °C thì bức tường sẽ ở 99,2.

Vậy thêm thép chẳng ích gì. Trong một thời gian dài, các nhà máy dừng ở đây. Chúng đưa 2 phần trăm cuối cùng lên ống khói, và người ta coi thế là một nhà máy tốt. Có lối nào khác xuyên qua bức tường không? Hãy nhìn lại @eq:cnt-equilibrium. Trong đó còn thứ thứ ba mà chúng ta chưa động đến.

::: check chk:the-staircase-two
1. Vì sao mỗi bậc của cầu thang lại ngắn hơn bậc trước?
2. Tầng thứ năm đưa độ chuyển hoá từ 98,2 lên 98,35 phần trăm. Lượng sulfur dioxide lên ống khói ít đi bao nhiêu, tính theo phần trăm của lượng trước đó?
3. "Có đủ tầng thì nhà máy đạt 100 phần trăm." Bạn trả lời gì?
:::
