---
title: Đường và biên giới
source: content/M2-solid-state-chemistry/09-empty-places/06-lines-and-borders.md
source_hash: 85102f7b
translator: agent:vi-2026-12
reviewed_by: ""
---

Không phải khuyết tật nào cũng là điểm. Hãy nhìn một hạt muối trong bếp dưới một kính lúp mạnh. Thường thì đó không phải là một khối lập phương mà là vài khối đã mọc vào nhau. Ở nơi hai khối gặp nhau, các hàng của khối này không khớp với các hàng của khối kia.

## Khuyết tật có độ dài và khuyết tật có diện tích {#sec:vac-lines}

@fig:vac-borders cho thấy ba cỡ khuyết tật. Ở một *điểm*, chỉ một chỗ sai, và cách đó ba bước bạn không còn thấy gì của nó. Ở một *đường*, một nửa tinh thể có nhiều hơn nửa kia một lớp, và lớp ấy kết thúc ở đâu đó bên trong. Nơi nó kết thúc là một đường chạy xuyên qua tinh thể. Ở một *biên giới*, hai hạt có hướng khác nhau chạm vào nhau.

::: figure fig:vac-borders {fig=m2-09-grains-and-borders width=1}
Bên trái: một điểm. Ở giữa: một đường, nhìn từ đầu của nó. Bên phải: biên giới giữa hai hạt.
:::

Vì sao điều này quan trọng? Hãy kéo nửa trên của tinh thể ở giữa sang phải. Lớp dư ra không phải lôi cả nửa trên theo mình. Nó nhận lấy nửa dưới của lớp kế bên, và bây giờ đến lượt lớp ấy kết thúc. Vậy khuyết tật dịch đi một bước, và chỉ một hàng của các hàng xóm phải buông nhau ra. Kim loại uốn cong được là nhờ vậy. Một chất rắn bền đến đâu là tuỳ vào những đường như thế, và chuyện này thuộc về một tập riêng, tập M8. Ở biên giới thì có những chuyện khác: các ion lạ tụ lại ở đó, và ion đi dọc theo biên giới dễ hơn đi xuyên qua hạt. Bạn sẽ gặp lại các biên giới ở Chương 10 đến 12.

Biên giới giữa hai hạt không phải là một khuyết tật điểm, và cũng không phải là một đám đông khuyết tật điểm. Bạn có thể lấp mọi chỗ trống ở biên giới, mà biên giới vẫn còn đó. Vì hai hạt vẫn quay về hai hướng khác nhau.

## Những khuyết tật nào buộc phải có {#sec:vac-must}

Trong Mục 9.3, tinh thể tự làm ra các chỗ trống, vì được chọn giữa rất nhiều chỗ thì đáng giá đến thế. Với các đường và các biên giới có như vậy không?

::: example ex:vac-line (Hoá đơn cho một đường)
*Một đường chạy xuyên qua một hạt cỡ 0,30 mm. Giả sử nó chỉ tốn 1 eV cho mỗi 400 pm chiều dài, một con số đặt ra cho ví dụ này. Ở 800 K, hạt có được lợi khi làm ra nó không?*

*Cái giá.* Có $0{,}30 \times 10^{-3}/(400 \times 10^{-12}) = 7{,}5 \times 10^5$ bước, vậy là 750 000 eV.

*Phần lợi.* Đường ấy có thể đi vào ở bất kì chỗ nào trong khoảng $(7{,}5 \times 10^5)^2$ chỗ, và điều này đáng giá $k_\mathrm{B}T\ln(5{,}6 \times 10^{11}) = 0{,}069 \times 27 = \qty{1.9}{eV}$. Cứ cho nó còn được rẽ ở mỗi bước, sang một trong ba hướng. Điều này đáng giá $k_\mathrm{B}T\ln 3 = \qty{0.076}{eV}$ cho mỗi bước, và 57 000 eV cho mọi bước.

*Nhìn lại.* Cái giá lớn gấp mười ba lần phần lợi, và một đường dài hơn chỉ làm cả hai lớn thêm. Một tinh thể ở trạng thái cân bằng không có đường nào như thế.
:::

Một điểm trả giá một lần, rồi được chọn giữa mọi chỗ của tinh thể. Một đường phải trả cho từng bước, và ở mỗi bước nó chỉ có vài hướng để chọn. Một biên giới phải trả cho từng mẩu diện tích của nó. Tất cả sự khác nhau là ở đó (@fig:vac-in-balance).

::: figure fig:vac-in-balance {fig=m2-09-what-can-be-in-balance width=1}
Điểm, đường và biên giới. Chỉ có điểm là tự bù được cái giá của mình.
:::

Vậy vì sao các chất rắn thật lại đầy đường và biên giới? Vì chúng đã được làm ra như thế. Một khối nóng chảy bắt đầu đông đặc ở nhiều nơi cùng lúc, và mỗi nơi bắt đầu có hướng của riêng nó. Các hạt lớn lên cho đến khi gặp nhau. Sau đó, tinh thể sẽ được lợi nếu mất đi các biên giới. Nhưng muốn vậy thì nhiều ion phải dời chỗ, mà khi lạnh chúng không làm thế. Khi nóng, các hạt lớn đúng là lớn thêm, còn các hạt nhỏ thì mất dần. Các đường và các biên giới kể về *quá khứ* của một tinh thể. Các chỗ trống kể về *nhiệt độ* của nó hoặc về chất bẩn trong nó.

::: example ex:vac-grain (Một hạt từ lọ muối)
*Một hạt có cạnh 0,30 mm có bao nhiêu chỗ trống của sodium do chính nó làm ra khi cân bằng, ở 800 K và ở 298 K?*

*Số chỗ.* Một ô mạng có cạnh 564,01 pm. Vậy hạt có $(0{,}30 \times 10^{-3}/564{,}01 \times 10^{-12})^3 = 1{,}5 \times 10^{17}$ ô và $6{,}0 \times 10^{17}$ chỗ cho sodium.

*Ở 800 K.* Với 4,7 phần triệu thì có $2{,}8 \times 10^{12}$ chỗ trống, khoảng ba nghìn tỉ. Nếu chỉ tính cái giá thì có $1{,}3 \times 10^{11}$.

*Ở 298 K.* Tỉ lệ là $2{,}6 \times 10^{-17}$, vậy có 16 chỗ. Nếu chỉ tính cái giá thì có khoảng một chỗ.

*Nhìn lại.* Một hạt muối lạnh, tinh khiết và kiên nhẫn sẽ đến gần sự hoàn hảo. Hạt muối trong bếp nhà bạn có calcium bên trong, nên nó còn ở xa điều đó.
:::

## Ai đúng? {#sec:vac-who}

Bây giờ bạn phân xử được cuộc cãi nhau ở trang đầu. Với sự kiên nhẫn và một mẹo, người ta nuôi được một tinh thể không có đường và không có biên giới. Với silicon, các nhà máy làm được điều này, với những tinh thể rộng 20 cm [@taishi2002]. Ở điểm này, người thứ nhất đúng. Nhưng các chỗ trống thì tự đến, trong mọi tinh thể đủ lớn và ấm hơn 0 K. Ở điểm này, người thứ hai đúng, và không ai làm gì được.

::: check chk:vac-must
1. Một tinh thể có 40 chỗ trống nằm cạnh nhau trong một lớp, như một cái đĩa nhỏ. Đó có còn là một khuyết tật điểm không? Hãy nêu một lí do.
2. Một mẩu kim loại được nung nóng thật lâu. Các hạt của nó lớn lên, và khi còn nóng nó có nhiều chỗ trống hơn. Vì sao loại khuyết tật này giảm mà loại kia lại tăng?
3. Một hạt muối tinh khiết phải lớn đến đâu để có một triệu chỗ trống của sodium khi cân bằng ở 298 K? Hãy dùng kết quả của @ex:vac-grain.
:::
