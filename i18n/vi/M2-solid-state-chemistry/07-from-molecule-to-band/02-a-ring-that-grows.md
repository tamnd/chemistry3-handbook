---
title: Một vòng lớn dần
source: content/M2-solid-state-chemistry/07-from-molecule-to-band/02-a-ring-that-grows.md
source_hash: 916d4a92
translator: agent:vi-2026-12
reviewed_by: ""
---

Sáu nguyên tử thì không có gì khó. Mười thì cần một máy tính bỏ túi. Với một trăm thì bạn cần một mẹo, và có một mẹo chỉ cần compa và thước.

## Một hình tròn cho mọi vòng {#sec:rtb-circle}

Hãy nhìn lại quy tắc. Độ cao của một mức so với $\alpha$ là $2\beta$ nhân với một cosin, và cosin là độ cao của một điểm đi quanh hình tròn. Vậy hãy vẽ một hình tròn có bán kính $2|\beta|$ và tâm ở độ cao $\alpha$. Đặt vào đó một đa giác có $N$ đỉnh, *đứng trên một đỉnh*. Độ cao của các đỉnh chính là các mức (@fig:rtb-circle). Bạn đã gặp mẹo này trong Q1 (@fig:huc-turn-the-polygon). Ở đó các đa giác là phân tử, còn ở đây chúng không ngừng lớn.

::: figure fig:rtb-circle {fig=m2-07-circle-gives-levels width=1}
Mười đỉnh cho mười mức. Hai đỉnh ở cùng một độ cao cho một cặp.
:::

::: example ex:rtb-ring-of-ten (Các mức của vòng mười)
Các đỉnh cách nhau 36°. Kể từ đỉnh dưới cùng, các góc là 0°, 36°, 72°, 108°, 144° và 180°, và hai lần cosin cho
$$ 2\text{; }\quad \qty{1.618}{}\text{; }\quad \qty{0.618}{}\text{; }\quad -\qty{0.618}{}\text{; }\quad -\qty{1.618}{}\text{; }\quad -2 $$
nhân với $\beta$, ở trên hay ở dưới $\alpha$. Số đầu và số cuối có một lần, bốn số kia có hai lần. Như vậy là $1 + 2\cdot 4 + 1 = 10$ mức.

*Kiểm tra.* Tổng của chúng phải bằng 0. Với mỗi số dương đều có một số âm lớn bằng nó.
:::

Bây giờ hãy để đa giác lớn lên. Với 20 đỉnh thì khó phân biệt nó với hình tròn, với 100 đỉnh thì bạn chỉ còn thấy một hình tròn. Các độ cao thì sao? Chúng ở lại giữa điểm thấp nhất và điểm cao nhất của hình tròn, vì không đỉnh nào rời được hình tròn. Và chúng không trải đều. Ở đáy và ở đỉnh, hình tròn chạy gần như nằm ngang, nên ở đó nhiều đỉnh của đa giác có độ cao gần bằng nhau. Ở hai bên, nó chạy thẳng lên, và các đỉnh cách xa nhau về độ cao. Hãy nhớ điều này. Nó trở lại ở @sec:rtb-on-its-side với một cái tên.

## Hai vạch không mức nào vượt qua {#sec:rtb-fixed-lines}

Một sợi dây thật không cắn đuôi mình. Nó có hai đầu. Điều đó có quan trọng không?

::: figure fig:rtb-ring-or-chain {fig=m2-07-ring-or-open-chain width=1}
Hai mươi nguyên tử thành một vòng và thành một chuỗi hở. Từng mức đứng ở chỗ khác, nhưng hai giới hạn thì như nhau.
:::

Quy tắc cho chuỗi hở cũng có trong Q1 (@eq:huc-chain): $E_j = \alpha + 2\beta\cos\frac{j\pi}{N+1}$. Các nguyên tử ở hai đầu chỉ có một hàng xóm, nên chuỗi không bao giờ xuống hẳn đến $\alpha + 2\beta$. Với hai mươi nguyên tử, mức thấp nhất ở $\alpha + 1{,}978\,\beta$. Các cặp của vòng không còn nữa, vì trong một chuỗi có hai đầu, sóng chạy đến cuối rồi quay lại, và trái với phải chỉ là một.

Vậy chuỗi không có cặp và không chạm vào hai giới hạn, còn vòng có cặp và chạm vào chúng. Với hai mươi nguyên tử bạn còn thấy chỗ khác nhau, với mười triệu thì không ai thấy được. *Từ đây chúng ta dùng vòng khi vòng dễ đếm hơn, và dùng chuỗi khi chuỗi dễ vẽ hơn.*

::: figure fig:rtb-become {fig=m2-07-levels-become-a-band width=1 interactive=levels-become-a-band}
Các chuỗi hở có từ 2 đến 40 nguyên tử. Các mức đậm giữ electron, nếu mỗi nguyên tử mang đến một electron. Trong hình động, bạn thêm từng nguyên tử một, và hình đếm các mức cho bạn.
:::

Hãy lấy dự đoán của bạn ra. Một chuỗi mười nguyên tử trải từ $\alpha + 1{,}919\,\beta$ đến $\alpha - 1{,}919\,\beta$, và khoảng cách là $3{,}84\,|\beta|$. Một chuỗi một trăm nguyên tử có $4{,}00\,|\beta|$. Vậy câu trả lời là "lớn hơn một chút", và cứ thêm mỗi nguyên tử thì cái "một chút" ấy lại nhỏ đi. Chuỗi dài gấp mười lần, còn thang cao thêm 4 phần trăm. Mọi mức mới đều phải chen vào *giữa* hai giới hạn cũ.

Đây có phải chỉ là chuyện về hai chữ cái không? Năm 2017, một nhóm ở Delft đã dựng những chuỗi như thế [@girovsky2017]. Họ làm bằng một mũi kim, trên một tấm đồng phủ một lớp nguyên tử chlorine (clo) dày đúng một nguyên tử. Chỗ nào thiếu một nguyên tử chlorine thì có một chỗ cho một electron. Mũi kim xếp từng chỗ như thế thành hàng, rồi đo mức thấp nhất của hàng. Một chỗ đứng riêng có mức ở khoảng 3,4 eV trên mức không của thí nghiệm. (Electronvolt, eV, là đơn vị tiện cho một electron. Một eV cho mỗi hạt là 96,485 kJ cho một mol hạt.) Trong những hàng xếp sát nhất, mức hạ xuống khi hàng dài ra, và từ tám chỗ trở đi nó ở lại 3,10 eV. Khi khoảng cách đến chỗ kế tiếp lớn gấp đôi, nó ở lại 3,35 eV, và chỉ cần ba chỗ. Mức hạ xuống rồi dừng lại, như trong @fig:rtb-become. Bạn sẽ dùng các con số này trong phần bài tập.

::: check chk:rtb-longer-chain
::: figure fig:rtb-check-longer {fig=m2-07-check-longer-chain width=1}
Ba chuỗi có cùng $\alpha$.
:::

1. Hai chuỗi nào trong ba chuỗi có cùng mối nối giữa các hàng xóm?
2. Trong hai chuỗi ấy, chuỗi nào dài hơn?
3. Cột c có số mức bằng cột a. Trong chuỗi của nó có gì khác?
4. Chuỗi của cột a được cho 800 nguyên tử thay vì 8. Khoảng cách giữa hai đầu của cột tăng bao nhiêu: khoảng 6 phần trăm, khoảng gấp đôi, hay khoảng một trăm lần?
:::

## Bao giờ thì đủ dài? {#sec:rtb-settles}

Một câu hỏi nữa. Một nguyên tử được lợi gì khi vào vòng? Hãy để mỗi nguyên tử mang đến một electron, lấp các mức từ dưới lên, cộng lại, rồi chia cho số nguyên tử.

::: example ex:rtb-energy-settles (Phần lợi của một nguyên tử)
*Hai nguyên tử.* Cả hai electron ngồi ở $\alpha + \beta$. Phần lợi là $2\beta$ cho hai nguyên tử, vậy mỗi nguyên tử được $1{,}000\,\beta$.

*Sáu nguyên tử.* Hai electron ở $\alpha + 2\beta$ và bốn ở $\alpha + \beta$ cho $8\beta$. Mỗi nguyên tử được $1{,}333\,\beta$.

*Mười nguyên tử.* $2 \cdot 2 + 4 \cdot 1{,}618 + 4 \cdot 0{,}618 = 12{,}94$, vậy mỗi nguyên tử được $1{,}294\,\beta$.

*Không có đầu cuối.* Các đỉnh lấp đều nửa dưới của hình tròn. Trung bình của cosin trên nửa này là $2/\pi$, nên mỗi electron được lợi $2\beta \cdot 2/\pi$. Đó là $\frac{4}{\pi}\beta = 1{,}273\,\beta$.

*Nhìn lại.* Chuỗi vô tận kém hơn vòng sáu và tốt hơn hai nguyên tử. Benzene là một con số may mắn, còn chuỗi vô tận thì không gặp may. Nó nhận trung bình.
:::

::: figure fig:rtb-settles {fig=m2-07-energy-for-each-atom width=1}
Phần lợi của mỗi nguyên tử trong các vòng có số nguyên tử chẵn, khi mỗi nguyên tử mang đến một electron.
:::

@fig:rtb-settles có hai hàng điểm. Các vòng 6, 10, 14 nguyên tử đi từ trên xuống, các vòng 4, 8, 12 nguyên tử đi từ dưới lên. Đó là quy tắc Hückel của Q1, và ở đây bạn thấy nó tắt dần. Vòng 14 lệch khỏi chuỗi vô tận chưa đến một phần trăm, và vòng 20 cũng vậy. Từ đó trở đi, nguyên tử cuối cùng không nhận ra chuỗi có hai mươi nguyên tử hay 10²⁰.

Đây là tin vui cho bạn. *Tính chất của một mẩu vật chất lớn đã ổn định sau vài chục nguyên tử.* Bạn không bao giờ phải làm phép cộng cho cả một hạt.
