---
local: file:///D:\OneDrive\Miscellany\Repositories\folder-srs
created: 2026-08-27
tags:
  - abandoned-project
---
- tracks all files in a folder
- command line with a database
- calculate interval in minutes: interval = this repetition - previous repetition
- starting interval 12 hours, starting interval multiplier 1.2
- repetition commands:
	- neutral
		- interval multiplier = 1.2 $\times$ interval multiplier
		- next interval = interval $\times$ interval multiplier
	- interested
		- interval multiplier unchanged
		- next interval = interval $\times$ interval multiplier
	- like
		- next interval = interval
	- important
		- next interval = 12 hours
	- boring
		- interval multiplier = interval multiplier$^2$
		- next interval = interval $\times$ interval multiplier
	- archive
		- next interval = 120 years
- track a file's processing percentage (ie, video time stamp, book pages)
	- try to finish any material in 72 hours
		- ie, if you processed a tenth of the material in the first repetition, next interval would become 7.2 hours
		- allow commands like `neutral -finish` to skip this process

Nope. I don't like the results, nor I think I will enjoy using it in the long term.
