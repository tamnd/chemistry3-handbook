---
title: Hiệu chính hay mang theo
source: content/F3-measurement-and-statistics-for-chemists/04-trueness-and-precision/04-correct-it-or-carry-it.md
source_hash: a132ff56
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã tìm ra đồng xu. Nó thêm 7,5 g vào mỗi số hiện. Bây giờ làm gì? Bạn có thể nhấc tấm bìa lên và lấy đồng xu ra, và đó là cách tốt nhất. Nếu không lấy ra được, từ nay hãy trừ 7,5 g khỏi mỗi số hiện. Quả táo hiện 157,5 g có khối lượng 150,0 g.

Đó là một [số hiệu chính]{.idx}: độ chệch với dấu ngược lại. Nghe đơn giản đến mức có người sẽ hỏi cần gì đến cả một mục. Nhưng số hiệu chính cũng là một con số đo được, nên nó có chỗ đáng ngờ của riêng nó. Và có những độ chệch mà bạn biết là có nhưng không biết lớn bao nhiêu. Hãy lấy một trường hợp nằm trên mọi cái cân của thế giới.

## Không khí nâng nó lên {#sec:tru-air}

Ở dưới nước, hòn đá có vẻ nhẹ hơn, vì nước đỡ một phần trọng lượng của nó. Không khí cũng làm thế, có điều ít hơn nhiều. Một vật 1 lít phải đẩy 1 lít không khí ra khỏi chỗ của mình. Chỗ không khí ấy nặng khoảng 1,2 g, và vật có vẻ nhẹ đi đúng chừng ấy.

Vậy một lít nước đặt lên cân sẽ hiện thiếu 1,2 g? Gần đúng. Cân đã được chỉnh bằng một quả cân thép, mà không khí cũng nâng cả thép. Nhưng một kilôgam thép chỉ chiếm một phần tám lít (@fig:tru-air-holds-up).

::: figure fig:tru-air-holds-up {fig=f3-04-air-holds-up width=0.9}
Một kilôgam nước và một kilôgam thép. Mỗi vật được nâng lên bằng trọng lượng của chỗ không khí mà nó chiếm. Hai khối lập phương vẽ cùng một tỉ lệ, còn các mũi tên thì không.
:::

::: derivation der:tru-air (Cân hiện gì, và trên đĩa có gì) {lean="none: một phương trình giải theo khối lượng"}
Một vật có khối lượng $m$ và khối lượng riêng $\rho$. Cân hiện $D$. Không khí có khối lượng riêng $\rho_\mathrm{air}$ và thép của các quả cân có $\rho_\mathrm{steel}$.

1. Vật chiếm thể tích $m/\rho$. Vậy nó đẩy đi một chỗ không khí có khối lượng $m\,\rho_\mathrm{air}/\rho$, và đĩa cân chỉ cảm thấy $m\,(1 - \rho_\mathrm{air}/\rho)$.
2. Số hiện $D$ nghĩa là: đĩa cân cảm thấy y như khi có một quả cân thép khối lượng $D$. Quả cân thép cũng được nâng lên, và đĩa cân cảm thấy $D\,(1 - \rho_\mathrm{air}/\rho_\mathrm{steel})$.
3. Hai cái bằng nhau, và ta giải theo khối lượng:
$$ m = D\,\frac{1 - \rho_\mathrm{air}/\rho_\mathrm{steel}}{1 - \rho_\mathrm{air}/\rho}. $$ {#eq:tru-air}
:::

Nếu vật làm bằng thép, phân số bằng 1 và số hiện là đúng. @fig:tru-air-correction có các trường hợp khác. Vật nhẹ hiện thiếu, và vàng hiện dư một chút.

::: figure fig:tru-air-correction {fig=f3-04-air-correction width=0.85}
Phải cộng bao nhiêu miligam vào số hiện 100 g, với những vật có khối lượng riêng khác nhau. Không khí có 1,2 kg/m³. Trục khối lượng riêng là trục logarit.
:::

::: example ex:tru-air (Một thứ dầu trên cái cân tốt)
Cân hiện \qty{50.000}{g} với một thứ dầu có khối lượng riêng \qty{910}{kg/m^3}. Có bao nhiêu dầu?
$$ m = \qty{50.000}{g} \cdot \frac{1 - \qty{1.2}{}/8000}{1 - \qty{1.2}{}/910} = \qty{50.059}{g}. $$
Cân hiện thiếu 59 mg. Chữ số cuối của nó là 1 mg, vậy độ chệch lớn gấp 59 lần bước nhỏ nhất mà nó hiện được, và lặp lại bao nhiêu lần cũng không bao giờ thấy.
:::

Con đường thứ hai đến cùng con số ấy: dầu chiếm 55,0 mL, tức là 66 mg không khí. Thép chiếm 6,25 mL, tức là 7,5 mg không khí. Hiệu là khoảng 59 mg.

Với cân nhà bếp, bạn quên hết chuyện này đi cũng được, vì 0,06 g nằm sâu dưới chữ số cuối của nó. Trong phòng thí nghiệm thì tuỳ câu hỏi, và F2, Chương 4 nói thêm về cân và không khí. Lord Rayleigh không được phép quên. Để tìm thể tích quả cầu của mình, ông cân chỗ nước làm đầy nó, 1833,99 g, và cộng thêm 2,31 g cho phần không khí [@rayleigh1893]. Không có bước này, thể tích đã sai 0,13 phần trăm.

## Chỗ đáng ngờ còn lại {#sec:tru-doubt-of-correction}

Ta đã lấy 1,2 kg/m³ cho không khí. Con số ấy có đúng với căn phòng của bạn hôm nay không? Khi không khí ấm hay khí áp kế xuống thấp, có thể là 1,15, còn một ngày lạnh với khí áp kế lên cao thì 1,25. Cứ cho là trong phòng mình, ta biết nó đến $\pm 0{,}02$. Khi ấy số hiệu chính 59 mg được biết đến $\pm 1$ mg.

Số hiệu chính làm đúng việc này. Nó lấy đi 59 mg và để lại 1 mg đáng ngờ. @fig:tru-correct-or-carry cho thấy sự khác nhau với thứ dầu ấy.

::: figure fig:tru-correct-or-carry {fig=f3-04-correct-or-carry width=0.9}
Ba cách báo cáo khối lượng dầu. Đường đứt nét là khối lượng của nó. Báo cáo thứ nhất có thanh ngắn và sai. Báo cáo thứ hai nhận rằng mình có thể sai 59 mg. Báo cáo thứ ba có số hiệu chính và chỗ đáng ngờ của số ấy.
:::

Cách thứ hai trung thực, nhưng nó bỏ phí điều bạn biết. Bản hướng dẫn quốc tế về độ không đảm bảo đòi cách thứ ba [@jcgm2008, 3.2.3 and 3.2.4]: hãy hiệu chính mọi ảnh hưởng mà bạn biết và đáng kể, rồi đưa chỗ đáng ngờ của số hiệu chính vào độ không đảm bảo.

Vậy hãy ghi cả hai, số hiện và số hiệu chính. Một báo cáo chỉ cho kết quả cuối cùng sẽ để ngỏ một câu hỏi khó chịu. Đã tính đến không khí hay chưa? Nếu hai người lần lượt hiệu chính cùng một thứ, độ chệch quay lại, với dấu kia.

## Khi bạn không hiệu chính được {#sec:tru-cannot-correct}

Hãy trở lại với cái nhãn của thanh kim loại. Vòng thứ hai thấp hơn vòng thứ nhất 0,0022 phần trăm. Ta có hiệu chính được không, bằng cách cộng 0,0022 vào mỗi kết quả của vòng thứ hai?

Để so các điểm với nhau thì được. Ở đó ta chỉ cần đưa hai vòng về cùng một mức, và mức nào cũng xong. Nhưng với cái nhãn thì mức nào là chuyện quan trọng. Ta không biết vòng nào đúng. Ta cũng có thể trừ 0,0022 khỏi vòng thứ nhất, và có lí y như vậy. Muốn hiệu chính thì phải biết giá trị hoặc biết nguyên nhân, mà ở đây ta không biết cái nào cả.

Điều ta biết là thế này. Nếu một trong hai vòng là đúng, thì trung bình của cả 100 kết quả, 0,0678 phần trăm, sai đi một nửa độ dời, tức 0,0011 phần trăm. Con số này đi vào độ không đảm bảo của cái nhãn (@fig:tru-label-of-the-rod). Nó gần gấp bốn lần 0,0003 phần trăm mà độ phân tán cho ta ở Chương 3. Độ phân tán cho ta biết trung bình của 100 số đọc này được biết tốt đến đâu. Nó không nói gì về magnesium trong thanh kim loại.

::: figure fig:tru-label-of-the-rod {fig=f3-04-label-of-the-rod width=0.85}
Cái nhãn của thanh kim loại. Ở trên là trung bình của hai vòng. Ở giữa là trung bình của tất cả với độ không đảm bảo lấy từ độ phân tán: không vòng nào trong hai vòng khớp với nó. Ở dưới là chính trung bình ấy với một nửa độ dời.
:::

0,0011 phần trăm đã đủ chưa? Nếu cả hai vòng cùng sai về một hướng thì chưa đủ, và 100 kết quả này không nói cho ta biết được. Làm sao đổi một phỏng đoán như thế thành một con số để cộng với độ phân tán là chuyện của Chương 5.

Thêm một lời cảnh báo. Kết quả không vừa ý bạn chưa phải là lí do để hiệu chính. Nếu phòng thí nghiệm bên cạnh tìm được 0,070 phần trăm, bạn có thể đi tìm một độ chệch trong công việc của mình, và cả trong công việc của họ. Muốn tìm ra nó thì phải làm phép thử, chứ đừng dời con số của mình cho đến khi khớp.

## Tốt nhất là để nó tự triệt tiêu {#sec:tru-cancel}

Độ chệch mà bạn không cho vào nhà thì khỏi phải hiệu chính. Hãy nghĩ lại những lần cân chất khí. Quả cầu gần 2 lít đẩy đi 2,2 g không khí, còn chất khí bên trong có khối lượng khoảng 2,3 g. Vậy sức nâng của không khí lớn ngang chính thứ cần đo. Mà nó chẳng giữ nguyên được lâu. Khi khí áp kế lên 1 phần trăm, sức nâng tăng 22 mg. Rayleigh thì đang tìm những phần mười của một miligam.

Ông có nên mỗi ngày đo áp suất, nhiệt độ và độ ẩm của không khí rồi hiệu chính không? Ông làm cách khác, học từ Regnault. Ở cánh tay kia của cân, ông treo một quả cầu thứ hai có cùng thể tích ngoài [@rayleigh1893]. Ông gọi nó là quả cầu giả (@fig:tru-dummy-globe).

::: figure fig:tru-dummy-globe {fig=f3-04-dummy-globe width=0.8}
Hai quả cầu cùng thể tích ngoài trên một cái cân. Không khí nâng cả hai như nhau, ngày khí áp kế lên cao cũng như ngày xuống thấp. Cái còn lại là chất khí trong quả cầu bên trái.
:::

Giờ thì không khí nâng cả hai bên, và nó cứ việc thay đổi từ ngày này sang ngày khác. Trong kết quả không có mặt con số nào về khối lượng riêng của không khí. Ông còn lau cả hai quả cầu trước mỗi lần cân, để không quả nào từ từ nặng lên trong mấy tuần ấy.

Đến giờ bạn đã gặp ý này mấy lần rồi. Mẫu trắng đi qua cùng công việc với mẫu. Viên bi A được cân trước và sau viên bi B. Điểm nào của thanh kim loại cũng có mặt trong cả hai vòng. Lỗi có thể cứ là điều chưa biết, miễn là nó như nhau ở hai phía của một hiệu.

Vậy đây là thứ tự để xử lí một độ chệch. Hãy bỏ nguyên nhân đi nếu bạn làm được. Nếu không, hãy sắp xếp công việc sao cho độ chệch tự triệt tiêu. Nếu cả điều ấy cũng không được, hãy đo nó, hiệu chính, và giữ lại chỗ đáng ngờ của số hiệu chính. Còn nếu bạn chỉ biết là có thể có một độ chệch, hãy nói ra điều đó bằng một độ không đảm bảo rộng hơn.

::: check chk:correct-it-or-carry-it
1. Một nhiệt kế hiện 0,6 °C trong nước đá đang tan và 100,2 °C trong hơi nước đáng lẽ phải có 100,0 °C. Nó hiện 50,4 °C trong một bể nước. Bạn sẽ báo cáo bao nhiêu, và bạn giả sử điều gì?
2. Một cái cân được chỉnh bằng các quả cân thép. Bạn cân một mẩu thép, một cái nút bần và một chiếc nhẫn vàng. Với thứ nào trong ba thứ, số hiện không cần hiệu chính vì không khí, và với thứ nào thì nó cao quá?
3. Bạn cân một bình không, rót vào 20 g dầu rồi cân lại. Phần không khí nâng chính cái bình có quan trọng không?
4. Một sinh viên tìm được 9,2 phần trăm chất béo trong một miếng phô mai có nhãn ghi 10 phần trăm. Từ đó cô cộng 0,8 vào mọi kết quả về sau. Làm thế sai ở chỗ nào?
:::
