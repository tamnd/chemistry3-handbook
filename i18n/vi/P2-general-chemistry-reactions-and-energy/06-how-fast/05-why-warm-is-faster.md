---
title: Vì sao ấm hơn thì nhanh hơn
source: content/P2-general-chemistry-reactions-and-energy/06-how-fast/05-why-warm-is-faster.md
source_hash: b432d7e7
translator: agent:vi-2026-12
reviewed_by: ""
---

Từ 25 lên 35 °C, hằng số tốc độ phản ứng của $\ce{N2O5}$ tăng từ $3{,}383 \times 10^{-5}$ lên $13{,}47 \times 10^{-5}$ mỗi giây. Đó là gấp bốn lần, chỉ với mười độ. Vì sao?

Hầu hết mọi người trả lời: phân tử ấm chuyển động nhanh hơn, nên chúng gặp nhau thường xuyên hơn. Điều đó đúng. Nhưng có đủ không? Hãy đoán xem: ở 35 °C các phân tử khí chuyển động nhanh hơn bao nhiêu so với ở 25 °C? Nhanh gấp 4 lần, nhanh hơn 40 phần trăm, hay 2 phần trăm?

::: example ex:fas-speed-is-not-enough (Mười độ làm phân tử nhanh thêm bao nhiêu)
Tốc độ trung bình của các phân tử khí tăng theo căn bậc hai của nhiệt độ tuyệt đối (tập P1, Chương 13). Từ 25 lên 35 °C nó tăng theo thừa số
$$ \sqrt{\frac{\qty{308.15}{K}}{\qty{298.15}{K}}} = \qty{1.017}{}. $$
Đó là 1,7 phần trăm. Ở cùng khối lượng riêng, các phân tử cũng gặp nhau thường xuyên hơn 1,7 phần trăm.
:::

Vậy phản ứng tăng 300 phần trăm, còn số lần gặp nhau tăng 2 phần trăm. Câu trả lời thường gặp sai lệch hơn một trăm lần. Phải có một thứ khác thay đổi.

## Phần lớn các lần gặp không gây ra gì {#sec:fas-rare-meetings}

Một phân tử khí gặp một phân tử khác thường xuyên đến mức nào? Với $\ce{N2O5}$ ở 1 bar và 25 °C, mô hình chất khí cho khoảng năm tỉ lần gặp trong mỗi giây. (Mô hình cần biết đường kính của phân tử. Ta lấy 0,45 nm.) Nếu lần gặp nào cũng dẫn đến phản ứng thì phần lớn chất khí đã mất đi trong một phần tỉ giây. Nhưng sau nhiều giờ vẫn còn một nửa.

Vậy gần như mọi lần gặp đều không gây ra gì. Các phân tử bật ra xa nhau, vẫn nguyên như cũ. Câu hỏi không phải là chúng gặp nhau thường xuyên đến mức nào. Câu hỏi là những lần gặp nào có tác dụng.

## Một lần gặp phải mang theo năng lượng {#sec:fas-energy-of-a-meeting}

Khi hai phân tử đến gần nhau, các electron của chúng đẩy nhau. Để một liên kết mới hình thành, các nguyên tử phải đến gần hơn nữa, và một liên kết cũ phải giãn ra trước khi đứt. Tất cả những việc này đều tốn năng lượng, và năng lượng duy nhất mà một lần gặp mang theo là năng lượng của chuyển động.

Không phải toàn bộ chuyển động đều có ích. Hai quả bóng đâm thẳng vào nhau thì ép mạnh vào nhau. Hai quả bóng chỉ sượt qua nhau thì hầu như không ép gì, dù chúng bay nhanh đến đâu. Quan trọng là phần chuyển động dọc theo đường nối hai tâm. Trong @fig:fas-two-molecules-meet bạn thấy bốn lần gặp. Ở lần thứ hai, quả bóng bay nhanh nhưng va theo một góc không tốt, và hai quả bóng bật ra.

::: figure fig:fas-two-molecules-meet {fig=p2-06-two-molecules-meet width=1 interactive=two-molecules-meet}
Hình vẽ của một mô hình với các quả cầu cứng. Chỉ phần năng lượng dọc theo đường nối tâm mới có tác dụng, và ở đây nó phải từ 50 kJ/mol trở lên.
:::

Từ đó ta có một mô hình đơn giản cho phản ứng giữa A và B.

::: model mod:fas-collision (Những va chạm có tác dụng) {lean="none: hình ảnh của một chất khí, được mô phỏng kiểm tra chứ không được chứng minh"}
- Các phân tử A và B là những quả cầu cứng trong một chất khí. Giữa hai lần gặp, chúng bay theo đường thẳng.
- Chất khí có một nhiệt độ duy nhất, và phản ứng không làm xáo trộn nó.
- Khi một A gặp một B, chúng phản ứng nếu năng lượng chuyển động của chúng dọc theo đường nối tâm bằng $E_\mathrm{a}$ hoặc lớn hơn. Nếu nhỏ hơn, chúng bật ra xa nhau.

Năng lượng nhỏ nhất đủ cho phản ứng, $E_\mathrm{a}$, là **năng lượng hoạt hoá**. Ta tính nó cho một mol lần gặp, theo kJ/mol.
:::

Mô hình này không chứa phương trình tốc độ phản ứng nào. Nó chỉ nói về từng quả cầu. Cả một đám đông quả cầu thì làm gì?

::: simulation sim:fas-collide (Một đám đông đĩa tròn) {sim=collide}
Chương trình đặt 1000 đĩa A và 1000 đĩa B vào một cái hộp phẳng rồi để chúng bay. Nó chỉ có các định luật chuyển động và quy tắc của @mod:fas-collision. Nó đếm số phản ứng trong mỗi picogiây, với những số lượng A và B khác nhau.

Các số đếm tuân theo định luật $r = k\,[\mathrm{A}]^a\,[\mathrm{B}]^b$ với $a = 1{,}006 \pm 0{,}019$ và $b = 0{,}992 \pm 0{,}019$. Các bậc là một và một. Không ai bảo chương trình như vậy.
:::

Bạn thấy lí do trong @fig:fas-collide. Cho vào lượng A gấp đôi thì mỗi B gặp A thường xuyên gấp đôi. Tốc độ tăng gấp đôi. Cho cả hai gấp đôi thì số lần gặp tăng bốn lần. Phương trình tốc độ phản ứng chính là số lần gặp nhau, nhìn từ rất xa.

::: figure fig:fas-collide {fig=p2-06-collide width=1 interactive=collide-crowd}
Một chất khí được dựng riêng cho hình này: 25 A và 25 B trong một hộp 8 nm ở 400 K, với năng lượng hoạt hoá 10 kJ/mol. Sau 40 ps còn 18 A, sau 200 ps còn 10. Quả cầu nào ra khỏi một cạnh thì đi vào ở cạnh đối diện.
:::

## Bao nhiêu lần gặp có tác dụng? {#sec:fas-fraction-above}

Các phân tử của một chất khí không có cùng năng lượng, và các lần gặp cũng vậy. Phần lớn các lần gặp là yếu, một số mạnh hơn, và một ít thì dữ dội. Lí thuyết chất khí cho biết chúng phân bố thế nào. Ở đây ta dùng kết quả của lí thuyết mà không chứng minh. Gọi $E$ là năng lượng dọc theo đường nối tâm, tính cho một mol lần gặp. Phần các lần gặp có năng lượng từ $E$ đến $E + \mathrm{d}E$ là
$$ \frac{1}{RT}\,e^{-E/RT}\,\mathrm{d}E. $$ {#eq:fas-energy-of-meetings}

Năng lượng trung bình là $RT$, bằng \qty{2.48}{kJ/mol} ở 25 °C. Một năng lượng hoạt hoá 50 kJ/mol lớn gấp hai mươi lần. Bao nhiêu lần gặp có được nó?

::: derivation der:fas-fraction-above (Phần các lần gặp có tác dụng)
Cộng phần của mọi năng lượng từ $E_\mathrm{a}$ trở lên:
$$ \int_{E_\mathrm{a}}^{\infty} \frac{1}{RT}\,e^{-E/RT}\,\mathrm{d}E = \left[-e^{-E/RT}\right]_{E_\mathrm{a}}^{\infty} = e^{-E_\mathrm{a}/RT}. $$
Ở cận trên, hàm mũ bằng không. Vậy phần các lần gặp có năng lượng từ $E_\mathrm{a}$ trở lên là
$$ f = e^{-E_\mathrm{a}/RT}. $$ {#eq:fas-fraction-above}
Với $E_\mathrm{a} = 0$ thì nó bằng 1: mọi lần gặp đều có tác dụng.
:::

::: lean der:fas-fraction-above
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra tích phân, với mọi nhiệt độ trên 0 K và mọi $E_\mathrm{a}$. Phần của mỗi năng lượng, $\frac{1}{RT}\,e^{-E/RT}$, được đưa vào nguyên như đã có. Việc các phân tử khí chia nhau năng lượng theo cách này thuộc về vật lí, và Lean không kiểm tra nó.
:::

::: example ex:fas-nine-in-five-billion (Chín lần gặp trong năm tỉ)
Lấy $E_\mathrm{a} = \qty{50}{kJ/mol}$. Ở 25 °C, phần có tác dụng là
$$ \exp\left(-\frac{\qty{50e3}{J/mol}}{\const[4]{R} \times \qty{298.15}{K}}\right) = \qty{1.74e-9}{}. $$
Trong năm tỉ lần gặp mỗi giây, khoảng chín lần đủ mạnh. Ở 35 °C, phần này là
$$ \exp\left(-\frac{\qty{50e3}{J/mol}}{\const[4]{R} \times \qty{308.15}{K}}\right) = \qty{3.35e-9}{}, $$
và như vậy có khoảng 17 lần.
:::

Chín thành mười bảy, như @fig:fas-rare-meetings cho thấy. Tổng số lần gặp hầu như không đổi, nhưng số lần có tác dụng tăng gần gấp đôi. Đây là câu trả lời cho câu hỏi của mục này. Nhiệt độ cao hơn không làm số lần gặp tăng lên bao nhiêu. Nó làm những lần gặp hiếm và mạnh nhiều lên hẳn.

::: figure fig:fas-rare-meetings {fig=p2-06-rare-meetings width=0.8}
Một phân tử $\ce{N2O5}$ trong chất khí của nó ở 1 bar. Trong một giây nó gặp khoảng 5 × 10⁹ phân tử khác, theo thuyết động học với đường kính giả định 0,45 nm. Chín trong số các lần gặp này có từ 50 kJ/mol trở lên ở 25 °C, và 17 lần ở 35 °C.
:::

Vì sao một thay đổi nhỏ của nhiệt độ có ảnh hưởng lớn như vậy ở ngoài xa kia? Hãy nhìn @fig:fas-energy-distribution. Ở chỗ có phần lớn các lần gặp, hai đường cong nằm chồng lên nhau. Càng ra xa, chúng càng khác nhau. Ở $E = RT$, mười độ thay đổi được ít. Ở hai mươi lần $RT$, chúng làm phần còn lại tăng gấp đôi. Năng lượng hoạt hoá càng cao thì những lần gặp có tác dụng càng nằm xa, và phản ứng càng nhanh lên nhiều khi ấm hơn.

::: figure fig:fas-energy-distribution {fig=p2-06-energy-distribution width=1}
Năng lượng của các lần gặp dọc theo đường nối tâm, với các quả cầu cứng. Mười độ hầu như không làm thay đổi đường cong. Phía trên 50 kJ/mol, chúng làm phần còn lại tăng gấp đôi, và chỉ thấy được điều đó khi phần đuôi được vẽ to hơn 10¹⁰ lần.
:::

Một hình dung thường gặp nói rằng trong khí ấm, mọi phân tử đều có nhiều năng lượng hơn trong khí lạnh. Hình này cho thấy điều đó sai. Khí lạnh cũng có vài lần gặp dữ dội, và khí ấm thì đầy những lần gặp yếu.

## Những gì mô hình bỏ qua {#sec:fas-what-the-model-leaves-out}

Phân tử không phải là quả cầu, và mô hình sai ở ít nhất ba chỗ.

- **Hình dạng.** Một phân tử có mặt trước và mặt sau. Nitrogen monoxide (nitơ monoxit) phản ứng với ozone (ozon) dễ hơn khi nguyên tử nitơ của nó ở phía trước, như trong @fig:fas-right-and-wrong-way. Vì vậy ngay cả một lần gặp mạnh cũng có thể không thành, vì phân tử va vào bằng mặt sai. Khi đó số phản ứng thật nhỏ hơn số mà mô hình cho, với một số phản ứng thì nhỏ hơn rất nhiều lần.
- **Nước.** Trong đồng hồ iodine, các hạt không ở trong chất khí. Chúng chen qua nước, và hai hạt gặp nhau thì ở cạnh nhau một lúc và va nhau nhiều lần. Thừa số $e^{-E_\mathrm{a}/RT}$ vẫn có mặt, nhưng cách ta đếm số lần gặp thì không còn dùng được.
- **Một phân tử tự vỡ ra.** $\ce{N2O5}$ có bậc một, nên tốc độ của nó không đếm số lần gặp của từng cặp. Dù vậy năng lượng của nó vẫn đến từ các lần gặp: chúng làm phân tử rung lên, và sau đó một liên kết đứt. Vì sao điều này lại cho bậc một là một câu đố vào năm 1921, và tập P4 sẽ giải nó.

::: figure fig:fas-right-and-wrong-way {fig=p2-06-right-and-wrong-way width=1}
NO phản ứng với ozone dễ hơn khi nitơ của nó ở phía trước. Hình vẽ: trong một thí nghiệm về phần phản ứng có phát sáng, cả hai phía đều phản ứng, phía nitơ thì thường xuyên hơn [@vandenende1980].
:::

::: check chk:why-warm-is-faster
1. Có phải mọi lần gặp trong một chất khí ở 35 °C đều mang nhiều năng lượng hơn mọi lần gặp ở 25 °C không?
2. Nhiệt độ tăng làm thay đổi thứ nào nhiều hơn: số lần gặp, hay phần có tác dụng trong đó?
3. Bạn nén chất khí lại, sao cho nồng độ của A và của B đều tăng gấp đôi. Nhiệt độ giữ nguyên. Theo mô hình, tốc độ thay đổi bao nhiêu lần? $e^{-E_\mathrm{a}/RT}$ có thay đổi không?
4. Hai phản ứng có năng lượng hoạt hoá 40 và 80 kJ/mol. Phản ứng nào nhanh lên nhiều hơn khi ấm hơn?
:::

Nếu hình ảnh này đúng thì nó đưa ra một dự đoán. Phần có tác dụng là $e^{-E_\mathrm{a}/RT}$, nên logarit của hằng số tốc độ phản ứng, vẽ theo $1/T$, phải là một đường thẳng. Sáu hằng số từ năm 1921 đang chờ phép thử này.
