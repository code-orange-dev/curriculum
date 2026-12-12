# Reading List

> One short list per session of [The Privacy Sessions](../SESSIONS.md). **(R)** = read before the session if you can; everything else is for going deeper. Primary sources first, then explainers. Links verified December 2026.

## Always useful

- [Bitcoin Wiki: Privacy](https://en.bitcoin.it/wiki/Privacy): the long-form reference on how Bitcoin privacy breaks
- [Bitcoin Optech topics](https://bitcoinops.org/en/topics/): one page per protocol, with a history of every related change
- [Bitcoin Core PR Review Club](https://bitcoincore.reviews): the model for our Review Circle and S3

## S1-S3 · Silent Payments

- **(R)** [BIP352: Silent Payments](https://github.com/bitcoin/bips/blob/master/bip-0352.mediawiki), at least "Overview" and "Creating outputs"
- [BIP352 reference.py and test vectors](https://github.com/bitcoin/bips/tree/master/bip-0352): our [lab](../labs/silent-payments/) uses the same vectors
- [Optech: Silent Payments](https://bitcoinops.org/en/topics/silent-payments/)
- [BIP352 Index Server Specification](https://github.com/silent-payments/BIP0352-index-server-specification): tweak servers vs remote scanners (S2)
- [BIP375](https://github.com/bitcoin/bips/blob/master/bip-0375.mediawiki) + [BIP374](https://github.com/bitcoin/bips/blob/master/bip-0374.mediawiki): sending SP with PSBTs and DLEQ proofs (hardware wallets)
- Bitcoin Core: [tracking issue #28536](https://github.com/bitcoin/bitcoin/issues/28536), [#35301](https://github.com/bitcoin/bitcoin/pull/35301) (merged September 2026), [#36338](https://github.com/bitcoin/bitcoin/pull/36338) (merged October 2026, S1), [#35302](https://github.com/bitcoin/bitcoin/pull/35302), [#32966](https://github.com/bitcoin/bitcoin/pull/32966) (S3)

## S4 · Chain analysis and fingerprinting

- **(R)** [Bitcoin Wiki: Blockchain attacks on privacy](https://en.bitcoin.it/wiki/Privacy#Blockchain_attacks_on_privacy)
- [Ishaana Misra: Wallet Fingerprinting](https://ishaana.com/blog/wallet_fingerprinting/): real wallets, real tells
- [Lumen Fingerprints](https://fungi-protocol.github.io/lumen-fingerprints/): an explorer of how transactions in recent blocks are built, field by field ([source](https://github.com/fungi-protocol/lumen-fingerprints))
- Ghesmati, Kern, Judmayer, Stifter, [Unnecessary Input Heuristics & PayJoin Transactions](https://eprint.iacr.org/2022/589) (2022)
- Hughes, [A Cypherpunk's Manifesto](https://www.activism.net/cypherpunk/manifesto.html) (1993)

## S5 · Coin selection and change

- **(R)** [Optech: Coin selection](https://bitcoinops.org/en/topics/coin-selection/)
- Erhardt, [An Evaluation of Coin Selection Strategies](https://murch.one/erhardt2016coinselection.pdf) (2016)
- [BIP329: Wallet label export](https://github.com/bitcoin/bips/blob/master/bip-0329.mediawiki) · [Optech: Wallet labels](https://bitcoinops.org/en/topics/wallet-labels/)

## S6 · Payjoin

- **(R)** [payjoin.org](https://payjoin.org): the why, plus who supports it
- [BIP77: Async Payjoin](https://github.com/bitcoin/bips/blob/master/bip-0077.md) · [BIP78: Payjoin](https://github.com/bitcoin/bips/blob/master/bip-0078.mediawiki)
- [Optech: Payjoin](https://bitcoinops.org/en/topics/payjoin/)

## S7 · Light clients and your own node

- **(R)** [Optech: Compact block filters](https://bitcoinops.org/en/topics/compact-block-filters/)
- [BIP157](https://github.com/bitcoin/bips/blob/master/bip-0157.mediawiki) · [BIP158](https://github.com/bitcoin/bips/blob/master/bip-0158.mediawiki)
- [Optech: Utreexo](https://bitcoinops.org/en/topics/utreexo/) · [Floresta](https://github.com/getfloresta/Floresta) · [Kyoto](https://github.com/2140-dev/kyoto)
- Satoshi, [Bitcoin whitepaper](https://bitcoin.org/bitcoin.pdf), §8 (SPV) and §10 (Privacy)

## S8 · Network privacy

- **(R)** [Bitcoin Core 31.0 release notes](https://bitcoincore.org/en/releases/31.0/): `-privatebroadcast` and embedded asmap
- [Bitcoin Core 32.1 release notes](https://bitcoincore.org/en/releases/32.1/): a fixed IP leak in private broadcast, new limits on its queue, and `asmap_version` in `getnetworkinfo`
- [BIP324: v2 P2P transport](https://github.com/bitcoin/bips/blob/master/bip-0324.mediawiki) · [Optech: v2 transport](https://bitcoinops.org/en/topics/v2-p2p-transport/)
- [Optech: Eclipse attacks](https://bitcoinops.org/en/topics/eclipse-attacks/)
- Biryukov, Khovratovich, Pustogarov, [Deanonymisation of clients in Bitcoin P2P network](https://arxiv.org/abs/1405.7418) (2014)
- May, [The Crypto Anarchist Manifesto](https://www.activism.net/cypherpunk/crypto-anarchy.html) (1988)

## S9 · CoinJoin and swaps

- **(R)** Maxwell, [CoinJoin: Bitcoin privacy for the real world](https://bitcointalk.org/index.php?topic=279249.0) (2013)
- [Optech: CoinJoin](https://bitcoinops.org/en/topics/coinjoin/) · [Optech: CoinSwap](https://bitcoinops.org/en/topics/coinswap/)
- Belcher, [Design for a CoinSwap implementation](https://gist.github.com/chris-belcher/9144bd57a91c194e332fb5ca371d0964)
- [JoinMarket](https://github.com/JoinMarket-Org/joinmarket-clientserver) · [openswap](https://github.com/citadel-foss/openswap)

## S10 · Lightning privacy

- **(R)** [Optech: Offers (BOLT12)](https://bitcoinops.org/en/topics/offers/)
- [BOLT12 spec](https://github.com/lightning/bolts/blob/master/12-offer-encoding.md)
- [Polar](https://lightningpolar.com): one-click regtest Lightning networks for the hands-on

## S11 · Ecash

- **(R)** [Optech: Ecash](https://bitcoinops.org/en/topics/ecash/)
- [cashu.space](https://cashu.space) · [fedimint.org](https://fedimint.org)
- Chaum, *Security without Identification: Transaction Systems to Make Big Brother Obsolete* (Communications of the ACM, 1985)

## Bonus · Collaborative transactions and Fungi

Fungi's docs are drafts and they change. Check the dates.

- **(R)** [Fungi protocol suite: introduction](https://fungi-protocol.github.io/docs/): the honest, semi-honest and Byzantine settings in one page ([source](https://github.com/fungi-protocol/docs))
- **(R)** *Collaborative transaction privacy*, the draft problem definition, under review in [fungi-protocol/docs#7](https://github.com/fungi-protocol/docs/pull/7): from payjoin to CoinJoin, and why each leaks
- [PSBT Scrubber (BIP draft)](https://github.com/fungi-protocol/docs/blob/main/docs/bip-drafts/scrubber.md): which PSBT fields are safe to hand to someone you don't trust
- Other draft chapters: cost function ([docs#15](https://github.com/fungi-protocol/docs/pull/15)), concurrent PSBT ([docs#16](https://github.com/fungi-protocol/docs/pull/16)), coalition formation ([docs#18](https://github.com/fungi-protocol/docs/pull/18))
- [BIP174: PSBT](https://github.com/bitcoin/bips/blob/master/bip-0174.mediawiki) · [BIP370: PSBT version 2](https://github.com/bitcoin/bips/blob/master/bip-0370.mediawiki): the format Fungi builds on
- [Transaction privacy simulator](https://fungi-protocol.github.io/tx-graph-privacy-vibes/): a toy town paying each other, seen by an analyst and by a participant. A teaching aid, not a measurement ([source](https://github.com/fungi-protocol/tx-graph-privacy-vibes))
- Code: [fungi](https://github.com/fungi-protocol/fungi) · [concurrent-psbt](https://github.com/fungi-protocol/concurrent-psbt)

---

Found a better source, or a dead link? PRs welcome. See [CONTRIBUTING.md](../CONTRIBUTING.md).
