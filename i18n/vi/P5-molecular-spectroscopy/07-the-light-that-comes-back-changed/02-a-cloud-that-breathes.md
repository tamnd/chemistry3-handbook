---
title: Một đám mây biết thở
source: content/P5-molecular-spectroscopy/07-the-light-that-comes-back-changed/02-a-cloud-that-breathes.md
source_hash: 7bb5a6ab
translator: agent:vi-2026-12
reviewed_by: ""
---

Nam châm có thể hút một cái đinh không phải là nam châm. Trước hết, nó biến cái đinh thành nam châm. Ánh sáng làm đúng như thế với một phân tử không có lưỡng cực.

## Ánh sáng tự tạo ra lưỡng cực {#sec:ram-makes-a-dipole}

Điện trường của ánh sáng kéo các electron về một phía, và nửa lượt đung đưa sau thì kéo về phía kia. Các hạt nhân nặng ở yên. Vì thế một phân tử trong ánh sáng có một lưỡng cực đung đưa, dù trước đó nó không có lưỡng cực nào:
$$ \mu = \alpha_\mathrm{p}\,\mathcal{E}. $$ {#eq:ram-dipole}
Con số $\alpha_\mathrm{p}$ cho biết đám mây mềm đến đâu. Từ Q1, bạn biết nó dưới tên độ phân cực hoá (@def:nud-polarizability).

::: figure fig:ram-makes-a-dipole {fig=p5-07-light-makes-a-dipole width=1}
Ba thời điểm trong một lượt đung đưa của ánh sáng, vẽ tay và không theo tỉ lệ. Điện trường kéo đám mây lên, thả nó ra, rồi kéo nó xuống. Phân tử có hai đầu bằng nhau, vậy mà trong mỗi lượt nó có lưỡng cực hai lần.
:::

Một lưỡng cực đung đưa thì phát ra ánh sáng, theo đúng nhịp đung đưa của nó. Nếu $\alpha_\mathrm{p}$ là một con số cố định, lưỡng cực đi đúng theo điện trường. Khi ấy ánh sáng đi ra có màu của đèn. Đó là ánh sáng Rayleigh.

Nhưng $\alpha_\mathrm{p}$ có cố định không? Các nguyên tử đang chuyển động. Khi một liên kết dài ra, các electron của nó bị giữ lỏng hơn.

::: figure fig:ram-long-and-short {fig=p5-07-cloud-long-bond-short-bond width=1}
Hydrogen ở ba khoảng cách. Nếu bị ép vào nhau thành một hạt nhân, nó sẽ là helium, còn khi ở xa nhau thì nó là hai nguyên tử. Các con số bên dưới là các độ phân cực hoá đo được [@cccbdbpolarizability2026], và diện tích của mỗi đám mây vẽ theo chúng.
:::

Hãy nhìn các con số trong @fig:ram-long-and-short. Trong cả ba hình vẫn là hai electron ấy. Khi hai proton ở cùng một chỗ, đám mây có độ mềm 0,21 Å³. Trong phân tử, nó là 0,79, và với hai nguyên tử ở xa nhau, nó là 1,33. Vậy trên đường từ ngắn đến dài, đám mây mềm dần. Trong một điệu múa, liên kết đi một chút về cả hai phía, và đám mây mềm ra rồi cứng lại theo nó. Đám mây *thở*.

## Một lượt đung đưa, ba nốt {#sec:ram-three-notes}

Bây giờ hãy ghép hai chuyển động lại. Ánh sáng đung đưa nhanh, và phân tử múa chậm. Với nitơ trong ánh sáng tím, ánh sáng đung đưa khoảng 11 lượt trong khi phân tử múa một lượt. Lưỡng cực làm gì?

::: figure fig:ram-three-notes {fig=p5-07-three-notes-from-one-swing width=1 interactive=three-notes-from-one-swing}
Các đường cong tính ra. Trên: một lưỡng cực đung đưa theo ánh sáng, trong khi độ cao của nó thở theo điệu múa. Dưới: chính đường cong ấy tách thành ba sóng có độ cao đều. Một sóng có nhịp của ánh sáng, một sóng chậm hơn, và một sóng nhanh hơn. Nhịp thở vẽ quá lên rất nhiều.
:::

Đường cong trên trong @fig:ram-three-notes là một sóng nhanh có độ cao lên rồi xuống. Một đường cong như thế không phải là một nốt thuần khiết. Nó là tổng của ba nốt thuần khiết, và bạn chứng minh được điều đó bằng một dòng trong sách giáo khoa.

::: derivation der:ram-three-notes (Các màu mới từ đâu ra) {lean="none: tích của hai cosin"}
*Dòng 1.* Điện trường của ánh sáng là $\mathcal{E}_0\cos\omega_0t$. Điệu múa thay đổi độ mềm một chút: $\alpha_\mathrm{p} = \alpha_0 + \alpha_1\cos\omega t$.

*Dòng 2.* Lưỡng cực là tích của chúng:
$$ \mu = \alpha_0\mathcal{E}_0\cos\omega_0t + \alpha_1\mathcal{E}_0\cos\omega t\,\cos\omega_0t. $$

*Dòng 3.* Tích của hai cosin bằng nửa tổng của hai cosin khác, $\cos a\cos b = \tfrac12\cos(a-b) + \tfrac12\cos(a+b)$. Vậy
$$ \mu = \alpha_0\mathcal{E}_0\cos\omega_0t + \tfrac12\alpha_1\mathcal{E}_0\cos(\omega_0-\omega)t + \tfrac12\alpha_1\mathcal{E}_0\cos(\omega_0+\omega)t. $$ {#eq:ram-three-notes}

Số hạng thứ nhất phát ra ánh sáng Rayleigh. Số hạng thứ hai là ánh sáng chậm hơn một nhịp của điệu múa: đó là vạch mới của @sec:ram-two-days. Số hạng thứ ba nhanh hơn đúng chừng ấy.
:::

Bạn có thể nghe được điều này. Khi một nốt từ cái loa to lên rồi nhỏ đi nhiều lần mỗi giây, trong phòng có nhiều nốt chứ không phải một. Một đài phát thanh cho độ cao của sóng đi theo giọng nói thì phát ra sóng cả ở bên cạnh tần số của mình, về hai phía.

Hãy nhìn con số ở giữa, $\alpha_1$. Nếu điệu múa không thay đổi độ mềm, $\alpha_1$ bằng 0, và cả hai vạch mới biến mất. Các màu mới không phụ thuộc vào việc $\alpha_0$ lớn bao nhiêu. Chúng phụ thuộc vào việc nó *thay đổi* bao nhiêu.

Phép tính này coi phân tử như một quả cầu nhỏ trên lò xo. Nó cho hai vạch mới cao bằng nhau, và điều đó sai. Muốn có độ cao đúng, bạn cần các mức, và chúng sẽ đến ở @sec:ram-gain-and-loss.

## Cái gì phải thay đổi {#sec:ram-what-must-change}

::: law law:ram-cloud-must-change (Đám mây phải thay đổi) {evidence=lab:ram-rasetti-1929 lean="none: một quy tắc chọn lọc, từ F7 và từ phép suy ra ba nốt"}
Một điệu múa chỉ hiện ra trong ánh sáng Raman trong một bậc nếu độ phân cực hoá của phân tử thay đổi khi các nguyên tử đi ngang vị trí nghỉ của chúng:
$$ \left(\frac{\mathrm{d}\alpha_\mathrm{p}}{\mathrm{d}q}\right)_0 \neq 0 . $$ {#eq:ram-slope}

*Giới hạn:* các đung đưa nhỏ, và ánh sáng có màu mà phân tử không hấp thụ. Định luật nói "có thể", không nói mạnh đến đâu.

*Bằng chứng:* nitơ và oxygen không có lưỡng cực ở bất cứ vị trí nào của điệu múa, vậy mà các vạch của chúng có trên các tấm kính ảnh năm 1929.
:::

Hãy so điều này với quy tắc của Chương 2 cho ánh sáng hồng ngoại. Ở đó, *lưỡng cực* phải thay đổi. Ở đây là *độ mềm*. Vậy với mỗi điệu múa, bạn hỏi hai câu. Điện tích có đung đưa không? Đám mây có thở không?

::: figure fig:ram-slope {fig=p5-07-slope-of-the-cloud width=1}
Độ mềm của đám mây carbon dioxide theo độ dịch chuyển trong hai điệu múa của nó. Các đường cong do chúng tôi vẽ để cho thấy hình dạng, không phải số đo. Trái: cùng nhịp. Đường cong đi qua điểm giữa với một độ dốc. Phải: ngược nhau. Đường cong là một thung lũng, và ở điểm giữa nó không có độ dốc.
:::

Lấy carbon dioxide. Trong điệu múa cùng nhịp, hai liên kết cùng dài ra rồi cùng ngắn lại. Liên kết dài làm đám mây mềm, liên kết ngắn làm đám mây cứng. Vì thế đường cong ở nửa trái của @fig:ram-slope có độ dốc.

Trong điệu múa ngược nhau, một liên kết dài ra trong khi liên kết kia ngắn lại. Nửa lượt sau thì đổi vai. Nhưng đó vẫn là phân tử ấy, nhìn từ phía sau! Nó phải có cùng độ mềm. Vì thế đường cong cao như nhau ở bên trái và bên phải, và ở giữa thì nó phẳng. Độ mềm có thay đổi một chút, nhưng nó thay đổi *hai lần* trong mỗi lượt đung đưa, và ánh sáng không tìm thấy nhịp của điệu múa trong đó. Dao động uốn cũng thế: uốn lên thì mềm bằng uốn xuống.

::: figure fig:ram-dances-twice {fig=p5-07-dances-of-co2-twice width=1}
Bốn điệu múa của carbon dioxide, mỗi điệu trả lời hai câu hỏi. Các số sóng là số đo [@nistco2vib2026], còn các lời đáp suy ra từ hình vẽ.
:::

Trong @fig:ram-dances-twice, mỗi điệu múa có một câu có và một câu không. Điệu nào tối trong ánh sáng này thì sáng trong ánh sáng kia. Đó không phải là chuyện ngẫu nhiên của riêng carbon dioxide, và @sec:ram-partners cho biết lí do.

Bây giờ bạn cũng biết Chương 6 muốn nói gì với "một loại ánh sáng khác". Ở đó, điệu múa cùng nhịp của carbon dioxide hiện ra thành hai vạch, ở 1285 và 1388 cm⁻¹, vì hai lần dao động uốn có năng lượng gần như bằng nó và trộn với nó.

::: figure fig:ram-check-which {fig=p5-07-check-raman-or-infrared width=1}
Cho phần tự kiểm tra: năm điệu múa, có mũi tên ở các nguyên tử.
:::

::: check chk:ram-which-light (Tự kiểm tra)
1. Với mỗi điệu trong năm điệu múa của @fig:ram-check-which, hãy nói: nó hiện ra trong ánh sáng hồng ngoại, trong ánh sáng Raman, trong cả hai hay không ở đâu?
2. Một phân tử có độ phân cực hoá lớn, và trong một điệu múa của nó, con số này không thay đổi. Bạn thấy gì trong ánh sáng Raman?
3. Trong một hình như @fig:ram-slope, đường cong là một thung lũng. Trong một lượt đung đưa của các nguyên tử, độ mềm lên rồi xuống mấy lần?
:::
