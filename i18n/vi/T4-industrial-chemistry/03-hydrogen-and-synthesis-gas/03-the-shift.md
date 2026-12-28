---
title: Phản ứng chuyển hoá
source: content/T4-industrial-chemistry/03-hydrogen-and-synthesis-gas/03-the-shift.md
source_hash: 8b9ff893
translator: agent:vi-2026-12
reviewed_by: ""
---

Khí đi ra từ ống có hydrogen, và cũng có carbon monoxide. Với ammonia thì carbon monoxide phải đi. Bạn có thể thử lấy nó ra. Ý hay hơn là bắt nó làm việc thêm một lần nữa.

## Thêm một hydrogen {#sec:rfm-one-more}

::: definition def:rfm-water-gas-shift (Phản ứng chuyển hoá CO bằng hơi nước) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Phản ứng chuyển hoá CO bằng hơi nước** là phản ứng của carbon monoxide với hơi nước, cho carbon dioxide và hydrogen:
$$ \ce{CO + H2O <=> CO2 + H2} , \qquad \Delta H^\circ = \qty{-41.2}{kJ/mol} , \quad \Delta S^\circ = \qty{-42.1}{J/(K.mol)} . $$ {#eq:rfm-shift}
:::

Một nguyên tử oxygen chuyển từ nước sang carbon monoxide. Nước đã mất oxygen của mình, và thứ ở lại là hydrogen. Rốt cuộc nhà máy lấy chỗ hydrogen này ra từ *nước*. Đó chính là chỗ thứ hai trong hình ở trang đầu.

Bây giờ hãy nhìn lại các dấu. Cả hai đều âm, ngược với reforming. Nhiệt bỏ phiếu "đi", còn entropy bỏ phiếu "ở lại". Vì thế phản ứng chuyển hoá thắng khi lạnh. Theo @eq:rfm-turning, nhiệt độ đổi chiều là 705 °C, và các sản phẩm thắng ở dưới đó. (Tính cả nhiệt dung thì khoảng 820 °C. Đường của phản ứng chuyển hoá nằm thoải đến mức chỉ cần sai một chút về độ cao là điểm cắt đã dời đi xa.)

Hai phân tử đi vào và hai phân tử đi ra. Vậy ở đây áp suất không làm được gì. Trong định luật
$$ K = \frac{p_{\mathrm{CO_2}}\; p_{\mathrm{H_2}}}{p_{\mathrm{CO}}\; p_{\mathrm{H_2O}}} $$ {#eq:rfm-shift-law}
áp suất gấp đôi làm phần trên lớn gấp bốn lần, và phần dưới cũng thế. Phân số vẫn như cũ.

Phản ứng này đã cũ. Felice Fontana tìm ra nó năm 1780, khi chưa ai cần dùng đến. Rất lâu sau đó, người ta vẫn làm hydrogen từ hơi nước và sắt, và dọc đường sắt biến thành iron oxide (sắt oxit). Chỉ khi các nhà máy ammonia ra đời và muốn thật nhiều hydrogen với giá rẻ, phản ứng chuyển hoá mới có chỗ của mình [@wikipediawatergasshift2026].

## Nóng và nhanh, hay mát và trọn vẹn {#sec:rfm-hot-or-cool}

::: figure fig:rfm-shift-equilibrium {fig=t4-03-shift-equilibrium width=1}
Hằng số của phản ứng chuyển hoá. Mỗi vạch của lưới ứng với mười lần lớn hơn. Ở trên đường đậm, các sản phẩm thắng.
:::

Ở 850 °C, trong ống, $K$ là 0,91 (@fig:rfm-shift-equilibrium). Phần lớn carbon monoxide vẫn y nguyên. Ở 400 °C nó là 12, và ở 200 °C là 236. Vậy nhà máy nên làm phản ứng chuyển hoá càng lạnh càng tốt.

Nhưng khi lạnh thì mọi thứ đều chậm. Đó là cuộc cãi vã muôn thuở của hoá học: *vì cân bằng thì nên mát, vì đồng hồ thì nên nóng.* Chất xúc tác giúp cái đồng hồ, và không thể thay đổi cân bằng. Mỗi chất xúc tác có một nhiệt độ thấp nhất mà ở đó nó vẫn còn làm việc đủ nhanh.

Còn một khó khăn thứ hai. Phản ứng chuyển hoá toả nhiệt. Nếu tầng xúc tác không mất nhiệt đi đâu cả thì khí nóng lên trong lúc phản ứng, và càng nóng lên thì nó càng làm hỏng cân bằng của chính mình.

::: figure fig:rfm-two-beds {fig=t4-03-two-beds-in-a-row width=1}
Khí của ống trên đường đi qua hai tầng xúc tác. Nhiệt độ ghi ở trên, carbon monoxide ghi ở dưới.
:::

Lời giải là hai tầng xúc tác với một thiết bị làm mát ở giữa (@fig:rfm-two-beds). Tầng thứ nhất nóng. Nó có iron oxide với một ít chromium oxide (crom oxit), làm việc từ 310 đến 450 °C, và lấy đi nhanh chóng phần lớn carbon monoxide. Rồi khí được làm mát. Tầng thứ hai có đồng, làm việc từ 200 đến 250 °C, và lấy đi phần lớn chỗ còn lại. Chỉ còn chưa đến một phần trăm carbon monoxide [@wikipediawatergasshift2026].

Sao không dùng riêng tầng mát? Đồng làm việc được ở 200 °C, nhưng nóng quá thì nó chịu thiệt: các hạt nhỏ của nó dính vào nhau mà lớn lên. Nếu tất cả khí của ống phản ứng ở đó, tầng này sẽ tự làm mình nóng lên đến gần 300 °C. Tầng thứ nhất gánh phần nhiệt lớn để tầng thứ hai được mát. Đồng cũng bị lưu huỳnh làm hại, nhiều hơn iron oxide.

::: example ex:rfm-two-beds (Tầng thứ nhất nóng lên đến đâu?)
*Câu hỏi.* Khí của @ex:rfm-tube-at-25-bar vào tầng thứ nhất ở 350 °C. Nó ra với 0,135 mol carbon monoxide. Khi ấy nó nóng bao nhiêu? Nhiệt dung của toàn bộ khí ở đây là 191 J/K, phản ứng chuyển hoá cho 38,2 kJ/mol ở 400 °C, và không mất chút nhiệt nào. Nó đã đạt cân bằng chưa?

*Carbon monoxide đã phản ứng.* $0{,}491 - 0{,}135 = 0{,}356$ mol.

*Nhiệt.* $0{,}356 \times 38{,}2 = 13{,}6$ kJ.

*Độ tăng.* $13{\,}600 / 191 = 71$ K. Vậy khí ra ở 421 °C.

*Đã đạt cân bằng chưa?* Bây giờ có $0{,}311 + 0{,}356 = 0{,}667$ mol carbon dioxide, $2{,}717 + 0{,}356 = 3{,}073$ mol hydrogen và $1{,}887 - 0{,}356 = 1{,}531$ mol hơi nước. Thể tích và áp suất triệt tiêu, nên chỉ cần số mol:
$$ \frac{\qty{0.667}{} \times \qty{3.073}{}}{\qty{0.135}{} \times \qty{1.531}{}} = \qty{9.9}{} . $$
Ở 421 °C, hằng số là 9,9. Khớp.

*Nhìn lại.* Độ tăng nhiệt và cân bằng đi cùng nhau. Phản ứng nhiều hơn nghĩa là nhiều nhiệt hơn, và nhiều nhiệt hơn nghĩa là phản ứng ít đi. Tầng xúc tác tìm ra nhiệt độ duy nhất mà ở đó cả hai đồng ý với nhau.
:::

Bạn có thấy khuôn mẫu không? Phản ứng nhận nhiệt cần ngọn lửa suốt dọc đường. Phản ứng toả nhiệt cần một chỗ nghỉ và một thiết bị làm mát. Ở Chương 4, tầng xúc tác của ammonia theo mẫu thứ hai, và ở Chương 6, tầng xúc tác cho sulfur trioxide (lưu huỳnh trioxit) theo mẫu ấy bốn lần liên tiếp.

::: figure fig:rfm-check-one-bed {fig=t4-03-check-one-bed width=1}
Câu hỏi tự kiểm tra. Lượng carbon monoxide còn lại, nếu khí của ống đạt cân bằng ở nhiệt độ ghi trên trục dưới.
:::

::: check chk:rfm-shift
1. Một nhà máy chỉ có một tầng xúc tác, và khí ra ở 400 °C. Đọc từ @fig:rfm-check-one-bed xem còn bao nhiêu carbon monoxide. Ở 250 °C thì là bao nhiêu?
2. Có người đề nghị tăng áp suất để nhiều carbon monoxide phản ứng hơn trong phản ứng chuyển hoá. Bạn nói gì?
3. Người khác lại đề nghị thêm hơi nước. Cách này có giúp không? Hãy nhìn @eq:rfm-shift-law.
4. Reforming cần nhiệt, còn phản ứng chuyển hoá chỉ đi xa khi mát. Vì sao nhà máy không đặt cả hai chất xúc tác vào một ống ở 600 °C?
:::
