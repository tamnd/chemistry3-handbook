---
title: Trong suốt, trắng hay có màu
source: content/M3-materials-chemistry/09-light-in-solids/02-clear-white-or-coloured.md
source_hash: 71b0a1c2
translator: agent:vi-2026-12
reviewed_by: ""
---
Bốn phần trăm không phải là nhiều. Bạn hầu như không để ý đến phần mà một mặt của chiếc cốc hắt lại. Nhưng một phần mất nhỏ cứ lặp đi lặp lại thì không còn nhỏ nữa. Mục này đếm các mặt.

## Hai mươi mặt {#sec:lum-twenty-faces}

Hãy hình dung một khối lập phương bằng thuỷ tinh trong, và bên cạnh là chính khối ấy nghiền thành bột mịn. Trong khối nguyên, ánh sáng gặp hai mặt. Trong bột, nó đi từ hạt ra không khí, từ không khí vào hạt, cứ thế hàng trăm lần. Ở mỗi mặt có vài phần trăm quay lại, còn các mặt nghiêng đưa phần còn lại đi khắp các phía. Không có ánh sáng nào mất đi, vì thuỷ tinh không giữ gì. Ánh sáng chỉ đi ra theo hướng khác, phần lớn ở phía mà nó đã đi vào. Mọi màu được đối xử gần như nhau. Ánh sáng đủ mọi màu đến từ mọi phía có một cái tên: *trắng* (@fig:lum-powder).

::: figure fig:lum-powder {fig=m3-09-glass-and-its-powder width=1}
Một thứ thuỷ tinh, hai vẻ ngoài. Trong khối nguyên, một tia gặp hai mặt. Trong bột, mỗi bước nó lại gặp một mặt, và nó trở ra theo hướng nào cũng có thể.
:::

Cần bao nhiêu mặt? Có hai cách đếm.

*Cách đơn giản* bỏ quên phần ánh sáng đã bị hắt lại. Mỗi mặt cho phần $1 - R$ đi qua, nên sau $N$ mặt còn

$$T_\text{đơn giản} = (1 - R)^N$$ {#eq:lum-simple-stack}

*Cách tốt hơn* nhớ đến phần ấy. Ánh sáng bị mặt thứ mười hắt lại sẽ gặp mặt thứ chín, và một phần của nó lại quay đầu đi tiếp về phía trước. Tính cả phần ánh sáng chạy qua chạy lại này thì

$$T = \frac{1}{1 + \dfrac{N R}{1 - R}}$$ {#eq:lum-stack}

Bạn tự tìm ra công thức này trong @exr:lum-stack-of-faces. Cả hai đều là mô hình. Chúng coi các mặt là phẳng và vuông góc với ánh sáng, còn sợi và hạt thật thì nằm nghiêng đủ mọi góc. Vậy hãy dùng chúng để thấy độ lớn của mọi thứ.

::: figure fig:lum-twenty {fig=m3-09-twenty-faces width=1 interactive=add-more-faces}
Phần còn lại sau một chồng mặt, theo @eq:lum-stack, một mô hình. Chiết suất của các sợi là 1,56. Giữa chúng là không khí, nước hoặc dầu. Hai mũi tên đánh dấu chỗ hai mươi mặt.
:::

::: example ex:lum-paper (Một chồng sợi với không khí, nước và dầu)
*Giấy làm từ cellulose, có chiết suất trung bình khoảng 1,56 [@yang2022cellulose]. Bao nhiêu ánh sáng đi qua hai mươi mặt khi giữa các sợi là không khí, nước hoặc dầu?*

*Một mặt.* Với không khí, phần bị hắt lại là $(0{,}56/2{,}56)^2$, tức là 4,8 phần trăm. Với nước, chiết suất 1,333, nó là 0,62 phần trăm. Dầu ô liu có chiết suất 1,47 [@chahdoura2023]. Khi đó nó là 0,088 phần trăm.

*Hai mươi mặt, cách đơn giản.* Không khí: $0{,}9521^{20} = 0{,}37$. Nước: 0,88. Dầu: 0,98.

*Hai mươi mặt, tính cả qua lại.* Không khí: $1/(1 + 20 \times 0{,}0479/0{,}9521) = 0{,}50$. Nước: 0,89. Dầu: 0,98.

*Nhìn lại.* Khi giữa chúng là không khí, hai mươi mặt hắt lại một nửa ánh sáng. Khi có dầu, chúng hắt lại hai phần trăm. Trong cả ba trường hợp, các sợi vẫn là một, và số sợi cũng vậy.
:::

Bậc chiết suất được bình phương, nên sự thay đổi mới lớn đến thế. Với dầu, bậc ấy nhỏ hơn với không khí sáu lần: 0,09 thay cho 0,56. Vì vậy mỗi mặt hắt lại ít hơn khoảng năm mươi lần.

## Chất béo đã làm gì {#sec:lum-spot}

Bây giờ chiếc túi nói ra bí mật của nó. Các sợi của giấy trong suốt, và giữa chúng là không khí. Chất béo đã đi vào các khe và đẩy không khí ra. Nó là một chất lỏng có chiết suất gần bằng của các sợi. Vì thế ánh sáng không còn thấy các mặt nữa. Ở chỗ vết ấy, nó đi thẳng.

Điều này giải thích cả hai cách nhìn cùng lúc (@fig:lum-spot). Trước cửa sổ, bạn nhìn phần ánh sáng *đi qua*, và qua vết ấy có nhiều ánh sáng hơn. Trên mặt bàn tối, bạn nhìn phần ánh sáng *trở lại*, và từ vết ấy có ít hơn. Sáng ở cách nhìn này và tối ở cách nhìn kia là cùng một sự việc, kể từ hai phía. Cái gì đã đi qua thì không trở lại được.

::: figure fig:lum-spot {fig=m3-09-spot-from-both-sides width=1}
Mặt cắt của tờ giấy, một phần khô và một phần có dầu. Phần khô đưa phần lớn ánh sáng trở lên. Phần có dầu cho phần lớn đi xuống. Không có thứ gì có màu được thêm vào.
:::

Áo ướt sẫm đi cũng vì lí do ấy, và cát ướt cũng vậy. Nước trong áo khô đi, không khí trở lại, và màu trắng về theo. Chất béo không khô, nên vết ấy ở lại. Trong @lab:lum-a-window-in-paper, bạn có thể thấy cả hai trên một tờ giấy.

Có làm được loại giấy trong suốt ngay từ đầu không? Được, nếu không để lại không khí trong nó. Một nhóm dùng một chất lỏng làm mềm các sợi, để chúng nhập vào nhau. Tờ giấy dày 60 µm, và 91,5 phần trăm ánh sáng lục đi qua [@chen2015paper]. Hai mặt có chiết suất 1,56 để lại 90,9 phần trăm. Vậy gần như toàn bộ phần mất của tờ giấy này là do hai mặt ngoài.

## Những lỗ nhỏ cỡ một bước sóng {#sec:lum-pores}

Một oxide như Al₂O₃ thì trong suốt khi là một tinh thể duy nhất, và người ta bán nó làm mặt kính đồng hồ: đó là sapphire. Cũng oxide ấy khi làm thành cốc hay đĩa thì trắng. Cái đĩa là một loại *gốm*, một chất rắn gồm nhiều hạt nhỏ được nhiệt làm cho dính liền vào nhau. Các mặt của nó từ đâu ra?

Không phải từ biên giới giữa các hạt. Ở đó ánh sáng đi từ oxide sang oxide, và chiết suất hầu như không đổi. Hai hạt Al₂O₃ quay lệch nhau chỉ chênh nhau nhiều nhất là 0,008. Khi đó phần bị hắt lại là 5 phần triệu. Chính là các *lỗ rỗng*, những lỗ nhỏ đầy khí còn sót lại giữa các hạt. Ở một lỗ rỗng, chiết suất nhảy từ 1,77 xuống 1 rồi trở lại.

Một lỗ rỗng gây hại đến đâu? Điều đó tuỳ vào cỡ của nó so với bước sóng (@fig:lum-pore).

::: figure fig:lum-pore {fig=m3-09-pore-size-and-colour width=1}
Do tính ra: ánh sáng của ba màu đi thẳng qua một tấm Al₂O₃ dày 1 mm. Một phần nghìn của tấm là lỗ rỗng. Từ trái sang phải chỉ có cỡ của các lỗ thay đổi.
:::

Tấm trong hình luôn có cùng một lượng chỗ trống, một phần nghìn. Khi các lỗ rộng 5 µm thì chúng ít, và một nửa ánh sáng đi thẳng qua. Hãy chia vẫn chỗ trống ấy thành những lỗ 400 nm: còn lại chưa đến một phần nghìn. Chia nhỏ hơn nữa, thành những lỗ 20 nm, thì tấm ấy trong suốt, vì 97 phần trăm ánh sáng vượt qua chúng. (Các con số này không tính hai mặt ngoài.)

Vậy cỡ tệ nhất là vào khoảng chính bước sóng của ánh sáng. Một lỗ nhỏ hơn sóng rất nhiều thì hầu như không bị để ý: sóng chỉ cảm thấy trung bình của oxide và lỗ. Ở giữa hai cỡ ấy, vào khoảng 50 nm, tấm này còn có thêm một trò. Nó tán xạ ánh sáng xanh lam nhiều hơn ánh sáng đỏ, giống như không khí của bầu trời (@sec:cfl-the-sky). Nhìn từ bên cạnh, nó hơi xanh, còn nhìn trước ngọn đèn, nó hơi vàng.

Điều này cho người làm gốm trong suốt biết phải làm gì. Các lỗ rỗng phải biến đi, cho đến khi còn chưa đến một phần vạn, hoặc chúng phải nhỏ hơn bước sóng rất nhiều. Việc này làm được. Trong một nghiên cứu, người ta làm những tấm dày 2 mm bằng một oxide có thêm nitrogen, gọi là AlON, từ bốn hỗn hợp. Tấm tốt nhất gần như không có lỗ rỗng. Ở bước sóng thuận lợi nhất của nó, trong vùng hồng ngoại, nó cho 87 phần trăm ánh sáng đi qua. Tấm kém nhất không bao giờ vượt quá 61 phần trăm, và những lỗ rỗng nhỏ còn sót lại ở các biên giới hạt của nó [@yang2022alon]. Một cái cân không phân biệt được bốn tấm ấy. Khối lượng riêng của chúng là 3,69 đến 3,70 g/cm³. Mắt thì phân biệt được.

::: figure fig:lum-ceramic {fig=m3-09-ceramic-without-pores width=1}
Hai tấm làm từ cùng một oxide. Bên trái có lỗ rỗng, bên phải không có. Các hạt như nhau, và biên giới của chúng được vẽ bằng nét mảnh, vì ánh sáng không để ý đến chúng.
:::

Màu trắng cũng có thể là một việc. Sơn tường phải che được những gì ở dưới nó bằng một lớp mỏng. Nó dùng những hạt có bậc chiết suất lớn nhất có thể, rộng khoảng nửa bước sóng. Chuyện này được kể trong E1 (@sec:glu-white).

## Bốn lí do của một vẻ ngoài {#sec:lum-four}

Bây giờ ta sắp xếp được rồi. Khi thấy một chất rắn, hãy hỏi hai câu. *Các electron của nó có giữ lấy ánh sáng không?* Và *trên đường đi có bao nhiêu mặt?*

::: figure fig:lum-four {fig=m3-09-four-reasons-for-a-look width=1}
Bốn vẻ ngoài và lí do của chúng: các electron làm gì, có bao nhiêu mặt, và mỗi loại một ví dụ.
:::

- *Trong suốt.* Vùng cấm rộng hơn 3,1 eV, nên không photon nhìn thấy nào đưa được một electron lên. Và có ít mặt.
- *Trắng.* Vùng cấm cũng rộng như thế, nhưng ánh sáng gặp nhiều mặt.
- *Có màu.* Một số photon bị giữ lại. Có thể vùng cấm nhỏ hơn 3,1 eV, hoặc những ion riêng lẻ trong chất rắn có những bậc của riêng chúng (@sec:mse-row).
- *Gương.* Các electron tự do đi theo ánh sáng và hắt nó lại. Đó là kim loại, và @sec:lum-mirror-edge cho thấy điều này diễn ra thế nào.

Hai vẻ đầu chỉ khác nhau ở *cấu trúc*, hai vẻ sau khác ở *electron*. Ranh giới này có ích. Cấu trúc thay đổi được bằng một chất lỏng, bằng áp suất hay bằng nhiệt, mà chất vẫn giữ nguyên. Muốn đổi các electron thì phải đổi chất.

Từ đó còn có thêm một quy tắc. Tinh thể có màu khi nghiền thành bột mịn thì nhạt đi. Ánh sáng quay lại sau một quãng ngắn, nên nó có ít thời gian để mất màu cho các electron. Tinh thể copper sulfate màu xanh lam cho một thứ bột màu xanh nhạt.

::: check chk:lum-frost
::: figure fig:lum-check-frost {fig=m3-09-check-frost-and-ice width=1}
Ba lớp trên một tấm sẫm màu: một phiến nước đá nhẵn, cũng nước đá ấy thành hạt nhỏ có không khí ở giữa, và cũng những hạt ấy có nước ở giữa.
:::

1. Nhìn từ trên xuống, lớp nào trắng, những lớp nào tối? Chiết suất của nước đá là 1,31.
2. Một mặt nằm giữa nước đá và nước hắt lại bao nhiêu? Hãy so sánh với một mặt nằm giữa nước đá và không khí.
3. Tuyết bắt đầu tan thì xám đi và trông như thuỷ tinh. Vì sao?
4. Kể ra hai cách làm cho một cái đĩa gốm trắng trong hơn mà không cần đổi chất.
:::
