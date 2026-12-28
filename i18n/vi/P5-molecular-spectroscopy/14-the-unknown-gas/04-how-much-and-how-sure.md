---
title: Bao nhiêu, và chắc chắn đến đâu
source: content/P5-molecular-spectroscopy/14-the-unknown-gas/04-how-much-and-how-sure.md
source_hash: f517eb26
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cái tên là một nửa câu trả lời. "Trong đó có ammonia" có thể nghĩa là một chai đầy hoặc một phân tử trong một triệu. Vì vậy nửa thứ hai của báo cáo là một con số, và đi cùng con số là một độ không đảm bảo.

## Từ diện tích đến lượng khí {#sec:unk-area}

Chương 5 đã cho thấy *diện tích* của một vạch trong độ hấp thụ đi cùng nhịp với số phân tử trong chùm sáng, còn độ cao thì không phải lúc nào cũng vậy (@sec:hcl-area). Vì thế người ta lấy những ống có lượng khí đã biết, mỗi lần đo diện tích của một vạch, rồi kẻ một đường thẳng qua các điểm. Sau đó người ta mang diện tích của mẫu chưa biết đến đường thẳng ấy và đọc lượng khí ở bên dưới.

::: figure fig:unk-area {fig=p5-14-area-to-amount width=1}
Năm lượng đã biết và một lượng chưa biết. Các con số là tự nghĩ ra, và các vòng rỗng cho biết điều đó.
:::

Trong hình, độ dốc là 0,0502 cho mỗi đơn vị. Mẫu chưa biết có diện tích 0,264, vậy lượng của nó là
$$ n = \frac{\qty{0.264}{}}{\qty{0.0502}{}} = \qty{5.3}{}\ \text{đơn vị}. $$

Có ba thứ phải giống nhau ở các ống đã biết và ở mẫu chưa biết: vạch, quãng đường của ánh sáng, và áp suất cùng nhiệt độ. Nếu mẫu chưa biết thì nóng còn các ống đã biết thì lạnh, các phân tử nằm trên những mức khác, và cùng một lượng khí cho vạch ấy một diện tích khác. Đây là một cái bẫy với các chất khí ấm, và một bài tập của chương nói về nó (@exr:unk-warm-gas).

Và diện tích của mẫu chưa biết nên nằm *giữa* các diện tích đã biết. Ra ngoài khoảng ấy, đường thẳng trong hình chỉ là một niềm hi vọng. Với một vạch mạnh, nó cong xuống, vì phần giữa đã đầy.

## Lượng nhỏ nhất còn lộ ra {#sec:unk-smallest}

Bây giờ đến đầu kia. Lượng khí ngày càng nhỏ. Khi nào thì vạch biến mất?

Nó không biến mất ngay một lúc. Nó chìm vào nhiễu, và có một thời gian hôm thì bạn thấy nó, hôm thì không (@fig:unk-smallest).

::: figure fig:unk-smallest {fig=p5-14-smallest-visible width=1 interactive=smallest-visible}
Một vạch ở một nửa giới hạn, ở đúng giới hạn và ở gấp đôi giới hạn. Đường nét đứt nằm ở mức ba lần nhiễu. Tính ra, với nhiễu tự nghĩ ra.
:::

Trên màn hình, bạn có thể đổi độ cao của vạch và số lần đo, rồi xem khi nào vạch hiện ra.

Trước hết cần một con số cho nhiễu. Hãy đến một chỗ không có vạch và đo ở đó nhiều lần, đúng như cách bạn đo một vạch. Các giá trị tản ra quanh số 0. Độ lệch chuẩn của chúng là $s_0$. Rồi người ta thoả thuận một ranh giới: chỉ cái gì lớn hơn $3s_0$ mới được tính là đã thấy. Khi không có vạch nào, nhiễu vượt qua ranh giới này chỉ khoảng một lần trong một nghìn lần thử.

::: definition def:unk-smallest-visible-amount (Lượng nhỏ nhất thấy được) {lean="none: một định nghĩa"}
Lượng nhỏ nhất thấy được là lượng có tín hiệu bằng ba lần độ tản của một phép đo trống:
$$ n_\text{min} = \frac{3s_0}{b} , $$ {#eq:unk-smallest}
trong đó $s_0$ là độ lệch chuẩn của phép đo trống và $b$ là độ dốc của đường thẳng qua các lượng đã biết.
:::

Đây là giới hạn phát hiện mà Chương 11 của tập A1 đưa ra cho mọi loại phép đo. Nếu bạn chưa đọc chương ấy thì cũng không mất gì: công thức ở trên là tất cả những gì ta cần từ nó.

Nhưng hãy nhìn lại hình một lần nữa, ở khung giữa. Lượng khí nằm đúng ở giới hạn, vậy mà vạch chỉ được tìm thấy trong 50 trên 100 lần thử. Vì sao? Tín hiệu trung bình bằng ba lần nhiễu. Trong một nửa số lần thử, nhiễu đẩy nó lên, còn trong nửa kia nhiễu đẩy nó xuống dưới ranh giới. Vậy "giới hạn" không phải là lượng mà bạn chắc chắn thấy. *Nó là lượng mà cứ hai lần bạn thấy một lần.* Ở gấp đôi giới hạn, vạch được tìm thấy trong cả 100 lần thử, và ở một nửa giới hạn thì trong 7 lần.

Vì vậy một người cẩn thận khi nói "ít hơn" thì nghĩ xem nên lấy con số nào. Chúng tôi lấy chính giới hạn, như phần lớn các báo cáo vẫn làm, và chúng tôi nói rõ điều đó.

::: example ex:unk-less-than (Không tìm thấy, và ít hơn)
Trong chai B có những cái kim của ammonia. Có người hỏi: trong đó có cả carbon monoxide không? Dải B kết thúc ở 1212, nên phải có người đo lại. Rồi bạn nhìn vào 2103, nơi một chiếc răng mạnh của carbon monoxide phải đứng, và không thấy gì ngoài nhiễu. Độ tản của diện tích ở đó là $s_0$ = 0,002. Độ dốc cho chiếc răng này là 0,0502 cho mỗi đơn vị. (Nhiễu và độ dốc là tự nghĩ ra.)

*Ước đoán.* Một phần trăm của các lượng mà ta đã có khi dựng đường chuẩn chăng?

*Phép tính.* Với @eq:unk-smallest
$$ n_\text{min} = \frac{3 \times \qty{0.002}{}}{\qty{0.0502}{}} = \qty{0.12}{}\ \text{đơn vị}. $$

*Điều này nghĩa là:* báo cáo viết "carbon monoxide: không tìm thấy, và ít hơn 0,12 đơn vị (vạch ở 2103 cm⁻¹, ba lần nhiễu)". Nó không viết "không có carbon monoxide". Và nó *không* nói rằng ai đó có thể thở chất khí này. Một dải giấy trong sách không phải là máy báo khí, và một con số nhỏ trong một phép tính không phải là một con số an toàn.
:::

Làm sao thấy được ít hơn nữa? Công thức có hai cái tay nắm. Độ dốc $b$ tăng theo quãng đường của ánh sáng: ống dài gấp đôi cho diện tích gấp đôi. Nhiễu $s_0$ giảm khi ta đo đi đo lại rồi lấy trung bình, theo căn bậc hai của số lần thử (@law:ftr-root-of-the-scans). Mười mét thay cho một mét được lợi mười lần. Mười phép đo thay cho một phép đo chỉ được lợi 3,2 lần. Vì vậy người săn những lượng nhỏ trước hết gấp ánh sáng qua lại giữa các tấm gương, sau đó mới chờ.

## Câu nói thành thật {#sec:unk-honest-sentence}

"Nó không có ở đó" là một câu về thế giới. "Tôi không tìm thấy nó" là một câu về bạn. Câu thứ ba mới là câu tốt: "Tôi không tìm thấy nó, và nếu có nhiều hơn chừng này thì tôi đã tìm thấy."

::: figure fig:unk-honest {fig=p5-14-honest-sentence width=1}
Bốn cách viết rằng không thấy một vạch. Vẽ phỏng.
:::

Chỉ cách cuối cùng cho người kế tiếp biết phải làm gì. Người ấy có thể đến đúng vạch ấy, đo với ít nhiễu hơn và tìm thấy 0,05 đơn vị. Khi ấy cả hai báo cáo đều đúng. Với câu "nó không có ở đó", một trong hai báo cáo sẽ phải sai.

Với lượng khí cũng vậy. "5,3" chưa đủ. Năm điểm đã biết nằm sát đường thẳng của chúng đến đâu? Diện tích của mẫu chưa biết đọc được chính xác đến đâu? Trong hình, các điểm lệch khỏi đường thẳng khoảng 0,003, tức là 0,06 đơn vị. Vì thế người ta viết 5,3 chứ không viết 5,2590. Làm sao rút ra một độ không đảm bảo đúng cách từ độ tản thì tập A1 có kể.

## Báo cáo trên một trang {#sec:unk-report}

Bây giờ tất cả vào chung một trang. Trang ấy có bảy ô, và chúng nằm theo thứ tự của công việc.

::: figure fig:unk-report {fig=p5-14-report-on-one-page width=1}
Báo cáo cho chai A. Bảy ô, và ô cuối cùng nói điều ta không biết. Vẽ phỏng.
:::

1. **Đã đo.** Cái gì, bằng ánh sáng nào, từ đâu đến đâu, ai đo và khi nào.
2. **Tốt không?** Mặt nền, nhiễu, phần đáy.
3. **Đã thấy.** Vị trí, răng, kim. Chưa có tên.
4. **Nghi phạm.** Tất cả, kể cả những nghi phạm mà bạn không thích.
5. **Hai nhân chứng.** Cho cái tên còn lại.
6. **Không phải là.** Những nghi phạm nào bị loại, và quan sát nào đã loại chúng.
7. **Chưa biết.** Lượng khí nếu bạn không đo nó, những đoạn phổ mà bạn không thấy, và những chất khí mà ánh sáng này không nhìn ra.

Hãy đưa trang ấy cho một người chỉ có dải giấy. Nếu người ấy đi lại được đúng con đường đó, và ở mỗi bước nói được "vâng, tôi cũng thấy vậy" hoặc "không, ở đây tôi thấy khác", thì báo cáo là tốt. Nó tốt ngay cả khi cái tên sai. Vì khi ấy sẽ có người tìm ra chỗ sai.

Ô thứ bảy trông yếu ớt, và người ta hay muốn bỏ nó đi. Hãy bỏ bất cứ thứ gì khác trước. Nó bảo vệ người đọc, và một ngày nào đó nó bảo vệ bạn.
