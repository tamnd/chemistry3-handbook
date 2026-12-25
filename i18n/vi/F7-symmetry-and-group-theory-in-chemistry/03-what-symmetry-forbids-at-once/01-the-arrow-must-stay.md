---
title: Mũi tên phải đứng yên
source: content/F7-symmetry-and-group-theory-in-chemistry/03-what-symmetry-forbids-at-once/01-the-arrow-must-stay.md
source_hash: aea9b87c
translator: agent:vi-2026-12
reviewed_by: ""
---

Moment lưỡng cực là một mũi tên thuộc về một phân tử. Chương 11 của P1 đã cộng nó lại từ nhiều mũi tên nhỏ (@sec:arrows-that-add). Ở đây ta không cộng. Ta chỉ hỏi một mũi tên như thế *có thể* nằm ở đâu.

## Một mũi tên và một phép {#sec:fbd-arrow}

Hãy nhìn $\ce{BF3}$ từ trên xuống. Giả sử nó có moment lưỡng cực, và hãy vẽ mũi tên vào một chỗ nào đó, chẳng hạn chỉ về nguyên tử fluorine thứ nhất. Bây giờ hãy quay 120°. Mũi tên thuộc về phân tử nên nó quay theo. Sau phép quay, nó chỉ về nguyên tử fluorine thứ hai.

Nhưng phép quay này là một phép của $\ce{BF3}$. Không ai nhận ra là nó đã được làm. Mọi điện tích nằm như trước, nên mũi tên cũng phải nằm như trước. Nó không thể vừa chỉ về nguyên tử thứ hai vừa chỉ về nguyên tử thứ nhất. Một mũi tên chỉ là một mũi tên.

::: figure fig:fbd-one-move {fig=f7-03-arrow-under-one-move width=1}
Một mũi tên trên $\ce{BF3}$, trước và sau phép quay 120°. Phân tử trông vẫn thế, mũi tên thì không. Trong mặt phẳng này, mũi tên duy nhất đứng yên là mũi tên dài bằng không.
:::

Mũi tên có thể dựng đứng trên mặt phẳng phân tử không? Phép quay 120° để nó yên ở đó, nên phép này không phản đối gì. Vậy hãy lấy phép tiếp theo. Mặt phẳng phân tử là một gương, và gương ấy lật ngược mũi tên. Vì thế mũi tên này cũng không thể có. Hai phép là đủ, và chẳng còn lại gì: $\ce{BF3}$ không có moment lưỡng cực.

Ta đã dùng điều gì về boron hay fluorine? Không dùng gì cả. Câu ấy cũng đúng cho $\ce{SO3}$, cho một cái chong chóng phẳng bằng bìa và cho mọi vật có hai phép này. Đây là câu ấy ở dạng chung.

::: proposition prop:fbd-neumann (Cái gì thuộc về một vật thì có các phép của vật ấy) {lean="none: đây là một nguyên lí vật lí về các tính chất của một vật, không phải một mệnh đề toán học"}
Nếu một phép giữ nguyên một vật, thì nó giữ nguyên mọi tính chất chỉ phụ thuộc vào vật ấy.
:::

Trong vật lí tinh thể, câu này gọi là *nguyên lí Neumann*. Bạn có thể dùng nó cho moment lưỡng cực, cho cách một tinh thể dẫn nhiệt, hoặc cho hình dạng của một đám mây electron. Nó chỉ đi theo một chiều. Một tính chất có thể có *nhiều* phép hơn vật. Khối lượng của một phân tử là một con số, và nó giữ nguyên dưới mọi phép có trên đời.

::: figure fig:fbd-stay {fig=f7-03-the-arrow-must-stay width=1 interactive=the-arrow-must-stay}
Ammonia và $\ce{BF3}$, mỗi phân tử có một mũi tên ở ba vị trí. Mũi tên xám là mũi tên đã bị một phép đưa đến chỗ sai. Ở ammonia, có một mũi tên trụ được qua cả sáu phép. Ở $\ce{BF3}$ không mũi tên nào trụ được.
:::

## Ba trường hợp đơn giản {#sec:fbd-cases}

Để thấy ô nào cho phép có mũi tên, hãy lấy lần lượt từng loại phép.

*Phép quay.* Nó chỉ để yên một mũi tên khi mũi tên nằm trên trục. Mọi mũi tên khác đều bị đưa đi vòng quanh. Vậy khi có một trục, mũi tên còn đúng một đường để nằm. Khi có hai trục cắt nhau, mũi tên sẽ phải nằm trên cả hai. Điều đó không thể có, và moment lưỡng cực bằng không.

*Phép gương.* Mũi tên nằm trong gương thì đứng yên. Mũi tên vuông góc với gương thì bị lật ngược. Mũi tên nằm nghiêng cũng bị đổi, vì phần vuông góc với gương của nó bị lật ngược.

*Phép nghịch đảo.* Nó lật ngược mọi mũi tên, dù mũi tên chỉ về đâu. Phân tử có tâm thì không có moment lưỡng cực. Phép quay phản xạ bậc 4 hoặc bậc 6 cũng không để lại gì. Phần quay trong nó chỉ cho phép đường của trục, và phần gương trong nó lại lật ngược đúng mũi tên ấy.

::: figure fig:fbd-in-a-mirror {fig=f7-03-arrow-in-a-mirror width=0.95}
Ba mũi tên và một cái gương mà bạn nhìn từ cạnh của nó. Mũi tên nằm trong gương thì đứng yên. Mũi tên vuông góc với gương bị lật ngược. Mũi tên nghiêng giữ phần nằm trong gương và đổi phần vuông góc.
:::

Bây giờ hãy đi qua các ô của Chương 2. Những ô nào còn giữ một đường cho mũi tên?

::: derivation der:fbd-dipole-groups (Những ô cho phép có lưỡng cực) {lean="none: đi lần lượt qua tên của các ô, làm bằng lời trong chính bài này"}
*Một trục và không có gì khác.* Đó là ô $\mathrm{C}_n$. Phép quay nào cũng để yên một mũi tên nằm trên trục. Được phép.

*Một trục với các gương dọc theo nó.* Đó là ô $\mathrm{C}_{n\mathrm v}$. Mũi tên trên trục nằm trong từng gương ấy. Được phép. Những đường thẳng có hai đầu khác nhau, chẳng hạn $\ce{HCl}$, cũng thuộc về đây.

*Một trục với một gương ngang.* Đó là ô $\mathrm{C}_{n\mathrm h}$ với $n \ge 2$. Trục đòi mũi tên nằm dọc theo mình, và gương lại lật ngược nó. Bị cấm.

*Các trục ngang.* Mọi ô có chữ D đều có hai trục cắt nhau. Bị cấm. Các ô của hình lập phương và của quả cầu cũng có nhiều trục. Bị cấm.

*Một trục quay phản xạ.* Trong $\mathrm{S}_{2n}$, mũi tên trên trục bị lật ngược. Bị cấm. Ô $\mathrm{C_i}$ có phép nghịch đảo. Bị cấm.

*Không có trục.* Trong $\mathrm{C_s}$, mũi tên có thể nằm bất cứ đâu trong gương. Trong $\mathrm{C_1}$ không có điều kiện nào, và mũi tên muốn chỉ đi đâu cũng được. Cả hai đều được phép.

Vậy chỉ có thể có moment lưỡng cực trong $\mathrm{C_1}$, $\mathrm{C_s}$, $\mathrm{C}_n$ và $\mathrm{C}_{n\mathrm v}$.
:::

::: figure fig:fbd-groups {fig=f7-03-groups-with-an-arrow width=1}
Các ô của Chương 2, và chỗ mà mỗi ô dành cho một mũi tên. Bốn họ có chỗ ấy. Ở các ô còn lại, luôn có một phép đưa mũi tên đi nơi khác hoặc lật ngược nó.
:::

Bạn không cần nhớ bảng nào cho việc này. Khi cầm mô hình trong tay thì còn ngắn hơn: *hãy cầm mô hình sao cho mũi tên sẽ chỉ lên trên. Có phép nào đổi hướng lên thành một hướng khác không?* Nếu tìm được một phép, thì không có moment lưỡng cực.

## Năm phân tử {#sec:fbd-five}

P1 đã tìm moment lưỡng cực của các chloromethane bằng cách cộng mũi tên (@ex:sha-chloromethanes). Dùng ô thì không phải cộng.

::: example ex:fbd-chloromethanes (Năm phân tử, không một phép cộng)
*Đề bài cho.* Các ô ở @sec:knd-replace: $\ce{CH4}$ là $\mathrm{T_d}$, $\ce{CH3Cl}$ là $\mathrm{C_{3v}}$, $\ce{CH2Cl2}$ là $\mathrm{C_{2v}}$, $\ce{CHCl3}$ là $\mathrm{C_{3v}}$ và $\ce{CCl4}$ là $\mathrm{T_d}$.

*Cần tìm.* Phân tử nào có thể có moment lưỡng cực, và dọc theo đường nào?

*Các ô có chữ T.* Chúng có bốn trục bậc 3 cắt nhau. Mũi tên sẽ phải nằm trên cả bốn. Vì thế methane và tetrachloromethane không có moment lưỡng cực.

*Các ô $\mathrm{C}_{n\mathrm v}$.* Mũi tên nằm trên trục chính. Ở $\ce{CH3Cl}$ và $\ce{CHCl3}$, đó là đường của liên kết C-Cl và đường của liên kết C-H. Ở $\ce{CH2Cl2}$, đó là đường chia đôi góc Cl-C-Cl.

*Kết quả.* Ba trong năm phân tử có thể có moment lưỡng cực, và với mỗi phân tử ta biết đường của nó trước mọi phép đo.

*Kiểm tra lại.* Các giá trị đo được là 0 với $\ce{CH4}$, 1,87 D với $\ce{CH3Cl}$, 1,60 D với $\ce{CH2Cl2}$, 1,01 D với $\ce{CHCl3}$ và 0 với $\ce{CCl4}$ [@nelson1967].
:::

::: figure fig:fbd-chloromethanes {fig=f7-03-chloromethanes-with-arrows width=1 interactive=chloromethanes-with-arrows}
Năm phân tử cùng các mũi tên. Độ dài của mũi tên theo đúng giá trị đo được. Mũi tên đi từ đầu âm sang đầu dương, tức là đi xa các nguyên tử chlorine. Hai trong năm phân tử không có mũi tên.
:::

Hãy để ý những gì cái ô đã không nói. Nó cho biết đường, nhưng không nói đầu nào dương. Nó cũng không cho biết độ dài. Muốn biết thì phải có các điện tích, hoặc một phép đo. Ta sẽ trở lại chuyện này ở @sec:fbd-possible.

::: example ex:fbd-three-benzenes (Ba cách đặt hai nguyên tử chlorine)
*Đề bài cho.* Benzene có hai nguyên tử chlorine thay cho hydrogen. Hai nguyên tử ấy có thể ở cạnh nhau, cách nhau một nguyên tử, hoặc đối diện nhau. Các nhà hoá học gọi ba dạng này là ortho, meta và para.

*Cần tìm.* Dạng nào không có moment lưỡng cực?

*Các ô.* Cả ba dạng đều phẳng. Ở dạng ortho còn lại một trục bậc hai. Nó nằm trong mặt phẳng và chạy giữa hai nguyên tử chlorine. Dạng meta cũng còn lại một trục, đi qua nguyên tử carbon nằm giữa chúng. Cả hai có ô $\mathrm{C_{2v}}$, và một mũi tên có thể nằm trên trục. Ở dạng para còn lại ba trục bậc hai: một trục đi qua cả hai nguyên tử chlorine, một trục vuông góc với nó trong mặt phẳng, và một trục dựng đứng trên mặt phẳng. Ô là $\mathrm{D_{2h}}$, và không thể có mũi tên nào.

*Kết quả.* Dạng para không có moment lưỡng cực.

*Kiểm tra lại.* Các giá trị đo được là 2,50 D, 1,72 D và 0 [@nelson1967]. Nhờ con số này, ta phân biệt được ba cái chai mất nhãn (@exr:sha-three-bottles).
:::

::: pitfall
"Hai trục" nghĩa là hai trục nằm trên hai đường *khác nhau*. Bromine pentafluoride có một phép quay nửa vòng và hai phép quay một phần tư vòng, và tất cả nằm trên cùng một đường. Như vậy chỉ là một trục, và nó cho phép có mũi tên.
:::

::: figure fig:fbd-dipole-or-not {fig=f7-03-check-dipole-or-not width=1}
Cho phần tự kiểm tra: năm phân tử. Hai trong số đó có thể có moment lưỡng cực.
:::

::: check chk:dipole-or-not
1. Hai phân tử nào trong @fig:fbd-dipole-or-not có thể có moment lưỡng cực? Dọc theo đường nào?
2. Với mỗi phân tử trong ba phân tử còn lại, hãy gọi tên một phép lật ngược mũi tên nằm trên trục chính.
3. Một phân tử có ô $\mathrm{C_s}$. Bạn biết gì về moment lưỡng cực của nó, và không biết gì?
4. Ammonia có ba gương. Vì sao chúng không cấm mũi tên, còn chỉ một gương trong mặt phẳng của $\ce{BF3}$ thì cấm?
:::
