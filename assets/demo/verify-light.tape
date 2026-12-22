# Verify the sealed chain, then read the headline number straight from the sealed results.
# Recorded with charmbracelet/vhs from the repository root: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 14
Set Width 1340
Set Height 330
Set Padding 24
Set Theme "Builtin Light"
Set TypingSpeed 30ms
Env PS1 "$ "
Env PYTHONDONTWRITEBYTECODE "1"
Hide
Type "clear" Enter
Show
Type "# Recompute the hash chain from disk and compare it with the sealed run (offline)" Enter
Sleep 500ms
Type "python3 scripts/verify_chain.py" Enter
Sleep 2500ms
Type "# The headline number, read from the sealed results file" Enter
Sleep 500ms
Type "python3 assets/demo/show_number.py" Enter
Sleep 5s
