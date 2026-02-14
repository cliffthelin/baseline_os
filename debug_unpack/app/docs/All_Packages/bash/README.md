# bash Documentation
## Man Page (bash)
```
BASH(1)	  General Commands Manual  BASH(1)

NAME
       bash - GNU Bourne-Again SHell

SYNOPSIS
       bash  [options]	[command_string	 |
       file]

COPYRIGHT
       Bash is Copyright (C) 1989-2022	by
       the Free Software Foundation, Inc.

DESCRIPTION
       Bash  is	 an  sh-compatible command
       language interpreter that  executes
       commands read from the standard in‐
       put  or from a file.  Bash also in‐
       corporates useful features from the
       Korn and C shells (ksh and csh).

       Bash is intended to be a conformant
       implementation  of  the	Shell  and
       Utilities portion of the IEEE POSIX
       specification	 (IEEE	  Standard
       1003.1).	 Bash can be configured to
       be POSIX-conformant by default.

OPTIONS
       All of the  single-character  shell
       options	documented in the descrip‐
       tion of the  set	 builtin  command,
       including  -o,  can  be used as op‐
       tions when the  shell  is  invoked.
       In  addition,  bash  interprets the
       following options when  it  is  in‐
       voked:

       -c	 If   the   -c	option	is
		 present,  then	  commands
		 are  read  from the first
		 non-option argument  com‐
		 mand_string.	 If  there
		 are arguments	after  the
		 command_string, the first
		 argument  is  assigned to
		 $0 and any remaining  ar‐
		 guments  are  assigned to
		 the  positional   parame‐
		 ters.	 The assignment to
		 $0 sets the name  of  the
		 shell,	 which	is used in
		 warning  and  error  mes‐
		 sages.
       -i	 If   the   -i	option	is
		 present, the shell is in‐
		 teractive.
       -l	 Make bash act	as  if	it
		 had been invoked as a lo‐
		 gin shell (see INVOCATION
		 below).
       -r	 If   the   -r	option	is
		 present,  the	shell  be‐
		 comes restricted (see RE‐
		 STRICTED SHELL below).
       -s	 If   the   -s	option	is
		 present, or if	 no  argu‐
		 ments remain after option
		 processing, then commands
		 are  read  from the stan‐
		 dard input.  This  option
		 allows the positional pa‐
		 rameters  to  be set when
		 invoking  an  interactive
		 shell or when reading in‐
		 put through a pipe.
       -v	 Print	shell  input lines
		 as they are read.
       -x	 Print commands and  their
		 arguments as they are ex‐
		 ecuted.
       -D	 A  list  of  all  double-
		 quoted	 strings  preceded
		 by  $	is  printed on the
		 standard  output.   These
		 are  the strings that are
		 subject    to	  language
		 translation when the cur‐
		 rent  locale  is not C or
		 POSIX.	 This implies  the
		 -n  option;  no  commands
		 will be executed.
       [-+]O [shopt_option]
		 shopt_option  is  one	of
		 the   shell  options  ac‐
		 cepted	  by   the   shopt
		 builtin     (see    SHELL
		 BUILTIN COMMANDS  below).
		 If	shopt_option	is
		 present,  -O	sets   the
		 value	of that option; +O
		 unsets it.  If	 shopt_op‐
		 tion is not supplied, the
		 names	and  values of the
		 shell options accepted by
		 shopt are printed on  the
		 standard  output.  If the
		 invocation option is  +O,
		 the  output  is displayed
		 in a format that  may	be
		 reused as input.
       --	 A  --	signals the end of
		 options and disables fur‐
		 ther  option  processing.
		 Any  arguments	 after the
		 -- are treated	 as  file‐
		 names	and arguments.	An
		 argument of - is  equiva‐
		 lent to --.

       Bash  also  interprets  a number of
       multi-character options.	 These op‐
       tions must appear  on  the  command
       line  before  the  single-character
       options to be recognized.

       --debugger
	      Arrange  for  the	  debugger
	      profile  to  be executed be‐
	      fore   the   shell   starts.
	      Turns  on extended debugging
	      mode (see the description of
	      the extdebug option  to  the
	      shopt builtin below).
       --dump-po-strings
	      Equivalent  to  -D,  but the
	      output is in the GNU gettext
	      po  (portable  object)  file
	      format.
       --dump-strings
	      Equivalent to -D.
       --help Display  a  usage message on
	      standard	output	and   exit
	      successfully.
       --init-file file
       --rcfile file
	      Execute  commands	 from file
	      instead of the  system  wide
	      initialization	      file
	      /etc/bash.bashrc	 and   the
	      standard	personal  initial‐
	      ization  file  ~/.bashrc	if
	      the   shell  is  interactive
	      (see INVOCATION below).

       --login
	      Equivalent to -l.

       --noediting
	      Do not use the GNU  readline
	      library	to   read  command
	      lines when the shell is  in‐
	      teractive.

       --noprofile
	      Do  not read either the sys‐
	      tem-wide	  startup     file
	      /etc/profile  or	any of the
	      personal	    initialization
	      files	  ~/.bash_profile,
	      ~/.bash_login,  or   ~/.pro‐
	      file.    By   default,  bash
	      reads these files when it is
	      invoked  as  a  login  shell
	      (see INVOCATION below).

       --norc Do  not read and execute the
	      system  wide  initialization
	      file   /etc/bash.bashrc  and
	      the personal  initialization
	      file  ~/.bashrc if the shell
	      is interactive.  This option
	      is  on  by  default  if  the
	      shell is invoked as sh.

       --posix
	      Change  the behavior of bash
	      where the default	 operation
	      differs from the POSIX stan‐
	      dard  to	match the standard
	      (posix mode).  See SEE  ALSO
	      below  for  a reference to a
	      document	that  details  how
	      posix  mode  affects  bash's
	      behavior.

       --restricted
	      The shell becomes restricted
	      (see  RESTRICTED	SHELL  be‐
	      low).

       --verbose
	      Equivalent to -v.

       --version
	      Show version information for
	      this instance of bash on the
	      standard	 output	 and  exit
	      successfully.

ARGUMENTS
       If arguments  remain  after  option
       processing,  and neither the -c nor
       the -s option  has  been	 supplied,
       the first argument is assumed to be
       the name of a file containing shell
       commands.   If  bash  is invoked in
       this fashion, $0 is set to the name
       of the file, and the positional pa‐
       rameters are set to  the	 remaining
       arguments.  Bash reads and executes
       commands	 from  this file, then ex‐
       its.  Bash's  exit  status  is  the
       exit status of the last command ex‐
       ecuted  in  the script.	If no com‐
       mands are executed, the exit status
       is 0.  An attempt is first made	to
       open the file in the current direc‐
       tory,  and,  if	no  file is found,
       then the shell searches the  direc‐
       tories in PATH for the script.

INVOCATION
       A  login	 shell	is one whose first
       character of argument zero is a	-,
       or one started with the --login op‐
       tion.

       An interactive shell is one started
       without	non-option  arguments (un‐
       less -s is specified)  and  without
       the -c option, whose standard input
       and  error  are	both  connected to
       terminals   (as	  determined	by
       isatty(3)), or one started with the
       -i  option.   PS1 is set and $- in‐
       cludes i if  bash  is  interactive,
       allowing	  a   shell  script  or	 a
       startup file to test this state.

       The following  paragraphs  describe
       how   bash   executes  its  startup
       files.  If any of the  files  exist
       but cannot be read, bash reports an
       error.	 Tildes	 are  expanded	in
       filenames as described below  under
       Tilde  Expansion	 in  the EXPANSION
       section.

       When bash is invoked as an interac‐
       tive login shell, or as	a  non-in‐
       teractive  shell	 with  the --login
       option, it first reads and executes
       commands from  the  file	 /etc/pro‐
       file,  if  that file exists.  After
       reading that  file,  it	looks  for
       ~/.bash_profile, ~/.bash_login, and
       ~/.profile,   in	 that  order,  and
       reads and  executes  commands  from
       the  first  one	that exists and is
       readable.  The  --noprofile  option
       may  be	used  when  the	 shell	is
       started to inhibit this behavior.

       When an interactive login shell ex‐
       its,  or	 a  non-interactive  login
       shell  executes	the  exit  builtin
       command, bash  reads  and  executes
       commands	 from the file ~/.bash_lo‐
       gout, if it exists.

       When an interactive shell  that	is
       not  a login shell is started, bash
       reads and  executes  commands  from
       /etc/bash.bashrc	 and ~/.bashrc, if
       these files exist.  This may be in‐
       hibited by using the --norc option.
       The --rcfile file option will force
       bash to read and	 execute  commands
       from	 file	   instead	of
       /etc/bash.bashrc and ~/.bashrc.

       When bash is  started  non-interac‐
       tively,	to run a shell script, for
       example, it looks for the  variable
       BASH_ENV	 in  the  environment, ex‐
       pands  its  value  if  it   appears
       there,  and uses the expanded value
       as the name of a file to	 read  and
       execute.	  Bash	behaves	 as if the
       following command were executed:
	      if [ -n "$BASH_ENV" ];  then
	      . "$BASH_ENV"; fi
       but  the value of the PATH variable
       is not used to search for the file‐
       name.

       If bash is invoked  with	 the  name
       sh,  it	tries to mimic the startup
       behavior of historical versions	of
       sh  as  closely	as possible, while
       conforming to the POSIX standard as
       well.  When invoked as an  interac‐
       tive login shell, or a non-interac‐
       tive shell with the --login option,
       it  first attempts to read and exe‐
       cute commands from /etc/profile and
       ~/.profile,  in	that  order.   The
       --noprofile  option  may be used to
       inhibit this  behavior.	 When  in‐
       voked  as an interactive shell with
       the name sh,  bash  looks  for  the
       variable	 ENV, expands its value if
       it is defined,  and  uses  the  ex‐
       panded  value as the name of a file
       to read and execute.  Since a shell
       invoked as sh does not  attempt	to
       read  and execute commands from any
       other startup files,  the  --rcfile
       option has no effect.  A non-inter‐
       active  shell invoked with the name
       sh does not  attempt  to	 read  any
       other  startup files.  When invoked
       as sh, bash enters posix mode after
       the startup files are read.

       When bash is started in posix mode,
       as with the  --posix  command  line
       option,	it follows the POSIX stan‐
       dard for startup	 files.	  In  this
       mode, interactive shells expand the
       ENV  variable and commands are read
       and executed from  the  file  whose
       name  is	 the  expanded	value.	No
       other startup files are read.

       Bash attempts to determine when	it
       is  being run with its standard in‐
       put connected to a network  connec‐
       tion,  as when executed by the his‐
       torical remote shell  daemon,  usu‐
       ally rshd, or the secure shell dae‐
       mon sshd.  If bash determines it is
       being run non-interactively in this
       fashion, it reads and executes com‐
       mands   from  /etc/bash.bashrc  and
       ~/.bashrc, if these files exist and
       are readable.  It will not do  this
       if  invoked  as sh.  The --norc op‐
       tion may be used	 to  inhibit  this
       behavior,  and  the --rcfile option
       may be used to force  another  file
       to  be  read,  but neither rshd nor
       sshd  generally	invoke	the  shell
       with those options or allow them to
       be specified.

       If  the	shell  is started with the
       effective user (group) id not equal
       to the real user	 (group)  id,  and
       the  -p	option is not supplied, no
       startup files are read, shell func‐
       tions are not  inherited	 from  the
       environment,	the	SHELLOPTS,
       BASHOPTS,  CDPATH,  and	GLOBIGNORE
       variables,  if  they  appear in the
       environment, are ignored,  and  the
       effective  user	id  is	set to the
       real user id.  If the -p option	is
       supplied at invocation, the startup
       behavior	 is  the same, but the ef‐
       fective user id is not reset.

DEFINITIONS
       The following definitions are  used
       throughout  the	rest of this docu‐
       ment.
       blank  A space or tab.
       word   A	 sequence  of	characters
	      considered  as a single unit
	      by the shell.  Also known as
	      a token.
       name   A word  consisting  only	of
	      alphanumeric  characters and
	      underscores,  and	 beginning
	      with an alphabetic character
	      or  an underscore.  Also re‐
	      ferred to as an identifier.
       metacharacter
	      A character that,	 when  un‐
	      quoted,	separates   words.
	      One of the following:
	      |	 & ; ( )  <  >	space  tab
	      newline
       control operator
	      A token that performs a con‐
	      trol function.  It is one of
	      the following symbols:
	      || & && ; ;; ;& ;;& ( ) | |&
	      <newline>

RESERVED WORDS
       Reserved	 words are words that have
       a special  meaning  to  the  shell.
       The  following words are recognized
       as reserved when unquoted  and  ei‐
       ther  the  first	 word of a command
       (see  SHELL  GRAMMAR  below),   the
       third word of a case or select com‐
       mand  (only  in	is  valid), or the
       third word of a for  command  (only
       in and do are valid):

       !  case	 coproc	 do done elif else
       esac fi for function if	in  select
       then until while { } time [[ ]]

SHELL GRAMMAR
       This  section  describes the syntax
       of the various forms of shell  com‐
       mands.

   Simple Commands
       A  simple  command is a sequence of
       optional variable assignments  fol‐
       lowed  by blank-separated words and
       redirections, and terminated  by	 a
       control	operator.   The first word
       specifies the command  to  be  exe‐
       cuted,  and  is	passed as argument
       zero.   The  remaining  words   are
       passed  as arguments to the invoked
       command.

       The return value of a  simple  com‐
       mand  is	 its exit status, or 128+n
       if the  command	is  terminated	by
       signal n.

   Pipelines
       A  pipeline is a sequence of one or
       more commands separated by  one	of
       the control operators | or |&.  The
       format for a pipeline is:

	      [time [-p]] [ ! ] command1 [
	      [|⎪|&] command2 ... ]

       The  standard output of command1 is
       connected via a pipe to	the  stan‐
       dard  input of command2.	 This con‐
       nection	is  performed  before  any
       redirections  specified by the com‐
       mand1(see REDIRECTION  below).	If
       |& is used, command1's standard er‐
       ror,  in	 addition  to its standard
       output, is connected to	command2's
       standard input through the pipe; it
       is  shorthand for 2>&1 |.  This im‐
       plicit redirection of the  standard
       error  to  the  standard	 output is
       performed  after	 any  redirections
       specified by command1.

       The  return status of a pipeline is
       the exit status of  the	last  com‐
       mand, unless the pipefail option is
       enabled.	  If  pipefail is enabled,
       the pipeline's return status is the
       value of the last (rightmost)  com‐
       mand  to	 exit with a non-zero sta‐
       tus, or zero if all  commands  exit
       successfully.  If the reserved word
       !   precedes  a	pipeline, the exit
       status of that pipeline is the log‐
       ical negation of the exit status as
       described above.	 The  shell  waits
       for all commands in the pipeline to
       terminate before returning a value.

       If  the time reserved word precedes
       a pipeline, the elapsed as well	as
       user  and  system  time consumed by
       its execution are reported when the
       pipeline terminates.  The -p option
       changes the output format  to  that
       specified by POSIX.  When the shell
       is  in posix mode, it does not rec‐
       ognize time as a reserved  word	if
       the  next  token begins with a `-'.
       The TIMEFORMAT variable may be  set
       to  a  format string that specifies
       how the timing  information  should
       be  displayed;  see the description
       of TIMEFORMAT under Shell Variables
       below.

       When the shell is  in  posix  mode,
       time  may be followed by a newline.
       In this case,  the  shell  displays
       the total user and system time con‐
       sumed  by  the  shell and its chil‐
       dren.  The TIMEFORMAT variable  may
       be  used	 to  specify the format of
       the time information.

       Each  command  in  a  multi-command
       pipeline,  where pipes are created,
       is executed in a subshell, which is
       a separate  process.   See  COMMAND
       EXECUTION  ENVIRONMENT  for  a  de‐
       scription of subshells and  a  sub‐
       shell environment.  If the lastpipe
       option  is  enabled using the shopt
       builtin	(see  the  description	of
       shopt below), the last element of a
       pipeline	 may  be  run by the shell
       process when job control is not ac‐
       tive.

   Lists
       A list is a sequence of one or more
       pipelines separated by one  of  the
       operators  ;, &, &&, or ||, and op‐
       tionally terminated by one of ;, &,
       or <newline>.

       Of these list operators, && and	||
       have  equal precedence, followed by
       ; and &, which  have  equal  prece‐
       dence.

       A  sequence of one or more newlines
       may appear in a list instead  of	 a
       semicolon to delimit commands.

       If  a  command is terminated by the
       control operator &, the shell  exe‐
       cutes the command in the background
       in  a subshell.	The shell does not
       wait for the command to finish, and
       the return status is 0.	These  are
       referred	 to  as	 asynchronous com‐
       mands.  Commands separated by  a	 ;
       are   executed	sequentially;  the
       shell waits  for	 each  command	to
       terminate in turn.  The return sta‐
       tus  is the exit status of the last
       command executed.

       AND and OR lists are  sequences	of
       one  or more pipelines separated by
       the && and  ||  control	operators,
       respectively.  AND and OR lists are
       executed	 with  left associativity.
       An AND list has the form

	      command1 && command2

       command2 is executed if,	 and  only
       if, command1 returns an exit status
       of zero (success).

       An OR list has the form

	      command1 || command2

       command2	 is  executed if, and only
       if,  command1  returns  a  non-zero
       exit  status.  The return status of
       AND and OR lists is the exit status
       of the last command executed in the
       list.

   Compound Commands
       A compound command is  one  of  the
       following.  In most cases a list in
       a command's description may be sep‐
       arated from the rest of the command
       by one or more newlines, and may be
       followed by a newline in place of a
       semicolon.

       (list) list  is	executed in a sub‐
	      shell (see COMMAND EXECUTION
	      ENVIRONMENT below for a  de‐
	      scription	 of a subshell en‐
	      vironment).   Variable   as‐
	      signments	 and  builtin com‐
	      mands   that   affect    the
	      shell's  environment  do not
	      remain in effect	after  the
	      command  completes.  The re‐
	      turn status is the exit sta‐
	      tus of list.

       { list; }
	      list is simply  executed	in
	      the  current  shell environ‐
	      ment.  list must	be  termi‐
	      nated   with  a  newline	or
	      semicolon.  This is known as
	      a group command.	The return
	      status is the exit status of
	      list.  Note that unlike  the
	      metacharacters  (	 and  ), {
	      and } are reserved words and
	      must occur where a  reserved
	      word is permitted to be rec‐
	      ognized.	 Since they do not
	      cause  a	word  break,  they
	      must  be separated from list
	      by  whitespace  or   another
	      shell metacharacter.

       ((expression))
	      The  expression is evaluated
	      according to the	rules  de‐
	      scribed  below  under ARITH‐
	      METIC  EVALUATION.   If  the
	      value  of	 the expression is
	      non-zero, the return  status
	      is  0;  otherwise the return
	      status is 1.  The expression
	      undergoes	 the  same  expan‐
	      sions  as	 if it were within
	      double  quotes,  but  double
	      quote  characters in expres‐
	      sion are	not  treated  spe‐
	      cially and are removed.

       [[ expression ]]
	      Return  a	 status	 of 0 or 1
	      depending on the	evaluation
	      of  the  conditional expres‐
	      sion  expression.	   Expres‐
	      sions  are  composed  of the
	      primaries	 described   below
	      under   CONDITIONAL  EXPRES‐
	      SIONS.   The  words  between
	      the [[ and ]] do not undergo
	      word  splitting and pathname
	      expansion.  The  shell  per‐
	      forms tilde expansion, para‐
	      meter  and  variable  expan‐
	      sion, arithmetic	expansion,
	      command	     substitution,
	      process  substitution,   and
	      quote removal on those words
	      (the  expansions	that would
	      occur if the words were  en‐
	      closed  in  double  quotes).
	      Conditional  operators  such
	      as -f must be unquoted to be
	      recognized as primaries.

	      When used with [[, the < and
	      >	  operators  sort  lexico‐
	      graphically using	 the  cur‐
	      rent locale.

       See  the	 description  of  the test
       builtin	command	  (section   SHELL
       BUILTIN	COMMANDS  below)  for  the
       handling of parameters (i.e.  miss‐
       ing parameters).

       When the == and	!=  operators  are
       used,  the  string  to the right of
       the operator is considered  a  pat‐
       tern  and  matched according to the
       rules described below under Pattern
       Matching, as if the  extglob  shell
       option  were enabled.  The = opera‐
       tor is equivalent to  ==.   If  the
       nocasematch  shell  option  is  en‐
       abled, the match is performed with‐
       out regard to the  case	of  alpha‐
       betic characters.  The return value
       is  0 if the string matches (==) or
       does not match  (!=)  the  pattern,
       and  1  otherwise.  Any part of the
       pattern may be quoted to force  the
       quoted  portion	to be matched as a
       string.

       An additional binary operator,  =~,
       is  available, with the same prece‐
       dence as == and	!=.   When  it	is
       used,  the  string  to the right of
       the operator is considered a  POSIX
       extended	  regular  expression  and
       matched	accordingly   (using   the
       POSIX  regcomp  and  regexec inter‐
       faces	usually	   described	in
       regex(3)).   The	 return value is 0
       if the string matches the  pattern,
       and  1  otherwise.   If the regular
       expression is syntactically  incor‐
       rect,  the conditional expression's
       return value is 2.  If the  nocase‐
       match  shell option is enabled, the
       match is performed  without  regard
       to  the	case of alphabetic charac‐
       ters.  If any part of  the  pattern
       is  quoted,  the	 quoted portion is
       matched	literally.    This   means
       every  character in the quoted por‐
       tion  matches  itself,  instead	of
       having any special pattern matching
       meaning.	  If the pattern is stored
       in a shell  variable,  quoting  the
       variable	 expansion  forces the en‐
       tire pattern to be  matched  liter‐
       ally.  Treat bracket expressions in
       regular	  expressions	carefully,
       since normal  quoting  and  pattern
       characters  lose their meanings be‐
       tween brackets.

       The  pattern  will  match   if	it
       matches	any  part  of  the string.
       Anchor the pattern using the ^  and
       $  regular  expression operators to
       force  it  to  match   the   entire
       string.	   The	  array	  variable
       BASH_REMATCH records which parts of
       the  string  matched  the  pattern.
       The  element  of	 BASH_REMATCH with
       index 0 contains the portion of the
       string matching the entire  regular
       expression.   Substrings matched by
       parenthesized subexpressions within
       the regular expression are saved in
       the remaining BASH_REMATCH indices.
       The element  of	BASH_REMATCH  with
       index  n	 is  the  portion  of  the
       string matching the  nth	 parenthe‐
       sized   subexpression.	Bash  sets
       BASH_REMATCH in the  global  scope;
       declaring  it  as  a local variable
       will lead to unexpected results.

       Expressions may be  combined  using
       the  following operators, listed in
       decreasing order of precedence:

	      ( expression )
		     Returns the value	of
		     expression.  This may
		     be	 used  to override
		     the normal precedence
		     of operators.
	      ! expression
		     True if expression is
		     false.
	      expression1 && expression2
		     True if both  expres‐
		     sion1 and expression2
		     are true.
	      expression1 || expression2
		     True  if  either  ex‐
		     pression1 or  expres‐
		     sion2 is true.

	      The  &&  and || operators do
	      not evaluate expression2	if
	      the  value of expression1 is
	      sufficient to determine  the
	      return  value  of the entire
	      conditional expression.

       for name [ [ in [ word ... ] ] ; ]
       do list ; done
	      The list of words	 following
	      in is expanded, generating a
	      list of items.  The variable
	      name  is set to each element
	      of this list  in	turn,  and
	      list  is executed each time.
	      If the in word  is  omitted,
	      the   for	 command  executes
	      list  once  for  each  posi‐
	      tional parameter that is set
	      (see PARAMETERS below).  The
	      return  status  is  the exit
	      status of the  last  command
	      that  executes.	If the ex‐
	      pansion of the items follow‐
	      ing in results in	 an  empty
	      list,  no	 commands are exe‐
	      cuted, and the return status
	      is 0.

       for (( expr1 ; expr2 ; expr3 )) ;
       do list ; done
	      First,  the  arithmetic  ex‐
	      pression	expr1 is evaluated
	      according to the	rules  de‐
	      scribed  below  under ARITH‐
	      METIC    EVALUATION.     The
	      arithmetic  expression expr2
	      is then evaluated repeatedly
	      until it evaluates to  zero.
	      Each time expr2 evaluates to
	      a	 non-zero  value,  list is
	      executed and the	arithmetic
	      expression  expr3	 is evalu‐
	      ated.  If any expression	is
	      omitted, it behaves as if it
	      evaluates	 to 1.	The return
	      value is the exit status	of
	      the  last	 command  in  list
	      that is executed,	 or  false
	      if any of the expressions is
	      invalid.

       select name [ in word ] ; do list ;
       done
	      The  list of words following
	      in is expanded, generating a
	      list of items, and  the  set
	      of expanded words is printed
	      on  the standard error, each
	      preceded by  a  number.	If
	      the  in word is omitted, the
	      positional  parameters   are
	      printed  (see PARAMETERS be‐
	      low).  select then  displays
	      the  PS3	prompt and reads a
	      line from the  standard  in‐
	      put.   If	 the line consists
	      of a number corresponding to
	      one of the displayed  words,
	      then  the	 value	of name is
	      set to that  word.   If  the
	      line is empty, the words and
	      prompt  are displayed again.
	      If EOF is read,  the  select
	      command  completes  and  re‐
	      turns 1.	 Any  other  value
	      read  causes  name to be set
	      to null.	The line  read	is
	      saved in the variable REPLY.
	      The  list	 is executed after
	      each selection until a break
	      command  is  executed.   The
	      exit status of select is the
	      exit status of the last com‐
	      mand  executed  in  list, or
	      zero if no commands were ex‐
	      ecuted.

       case word in [ [(] pattern [ | pat‐
       tern ] ... ) list ;; ] ... esac
	      A case command first expands
	      word, and tries to match	it
	      against	each   pattern	in
	      turn,  using  the	  matching
	      rules  described	under Pat‐
	      tern  Matching  below.   The
	      word is expanded using tilde
	      expansion,   parameter   and
	      variable	expansion,  arith‐
	      metic   expansion,   command
	      substitution,  process  sub‐
	      stitution and quote removal.
	      Each pattern examined is ex‐
	      panded  using  tilde  expan‐
	      sion, parameter and variable
	      expansion, arithmetic expan‐
	      sion, command  substitution,
	      process	substitution,  and
	      quote removal.  If  the  no‐
	      casematch	 shell	option	is
	      enabled, the match  is  per‐
	      formed without regard to the
	      case  of	alphabetic charac‐
	      ters.   When  a	match	is
	      found,   the   corresponding
	      list is executed.	 If the ;;
	      operator is used, no  subse‐
	      quent  matches are attempted
	      after  the   first   pattern
	      match.  Using ;& in place of
	      ;;  causes execution to con‐
	      tinue with the list  associ‐
	      ated  with  the  next set of
	      patterns.	  Using	  ;;&	in
	      place of ;; causes the shell
	      to  test	the  next  pattern
	      list in  the  statement,	if
	      any, and execute any associ‐
	      ated  list  on  a successful
	      match, continuing	 the  case
	      statement	 execution  as	if
	      the  pattern  list  had  not
	      matched.	The exit status is
	      zero  if no pattern matches.
	      Otherwise, it  is	 the  exit
	      status  of  the last command
	      executed in list.

       if list; then list; [ elif list;
       then list; ] ... [ else list; ] fi
	      The if list is executed.	If
	      its exit status is zero, the
	      then list is executed.  Oth‐
	      erwise, each  elif  list	is
	      executed in turn, and if its
	      exit  status  is	zero,  the
	      corresponding then  list	is
	      executed	 and  the  command
	      completes.   Otherwise,  the
	      else  list  is  executed, if
	      present.	The exit status is
	      the exit status of the  last
	      command executed, or zero if
	      no condition tested true.

       while list-1; do list-2; done
       until list-1; do list-2; done
	      The  while  command continu‐
	      ously  executes	the   list
	      list-2  as  long as the last
	      command in the  list  list-1
	      returns  an  exit	 status of
	      zero.  The until command	is
	      identical	 to the while com‐
	      mand, except that	 the  test
	      is  negated:  list-2 is exe‐
	      cuted as long  as	 the  last
	      command  in list-1 returns a
	      non-zero exit  status.   The
	      exit status of the while and
	      until  commands  is the exit
	      status of the  last  command
	      executed	in list-2, or zero
	      if none was executed.

   Coprocesses
       A coprocess is a shell command pre‐
       ceded by the coproc reserved  word.
       A  coprocess  is executed asynchro‐
       nously in a  subshell,  as  if  the
       command	had  been  terminated with
       the & control operator, with a two-
       way pipe	 established  between  the
       executing shell and the coprocess.

       The syntax for a coprocess is:

	      coproc [NAME] command [redi‐
	      rections]

       This   creates  a  coprocess  named
       NAME.  command may be either a sim‐
       ple command or a	 compound  command
       (see above).  NAME is a shell vari‐
       able  name.   If	 NAME  is not sup‐
       plied, the default name is COPROC.

       The recommended form to use  for	 a
       coprocess is

	      coproc NAME { command [redi‐
	      rections]; }

       This  form  is  recommended because
       simple commands result in  the  co‐
       process	always being named COPROC,
       and it is simpler to use	 and  more
       complete	 than  the  other compound
       commands.

       If command is a	compound  command,
       NAME  is optional. The word follow‐
       ing coproc determines whether  that
       word  is	 interpreted as a variable
       name: it is interpreted as NAME	if
       it  is not a reserved word that in‐
       troduces a  compound  command.	If
       command	is  a simple command, NAME
       is not allowed; this  is	 to  avoid
       confusion   between  NAME  and  the
       first word of the simple command.

       When the coprocess is executed, the
       shell  creates  an  array  variable
       (see  Arrays  below)  named NAME in
       the context of the executing shell.
       The standard output of  command	is
       connected  via a pipe to a file de‐
       scriptor in  the	 executing  shell,
       and  that  file	descriptor  is as‐
       signed to  NAME[0].   The  standard
       input of command is connected via a
       pipe  to	 a  file descriptor in the
       executing shell, and that file  de‐
       scriptor	 is  assigned  to NAME[1].
       This pipe is established before any
       redirections specified by the  com‐
       mand  (see REDIRECTION below).  The
       file descriptors can be utilized as
       arguments  to  shell  commands  and
       redirections  using  standard  word
       expansions.  Other than those  cre‐
       ated to execute command and process
       substitutions, the file descriptors
       are not available in subshells.

       The process ID of the shell spawned
       to  execute the coprocess is avail‐
       able as the value of  the  variable
       NAME_PID.  The wait builtin command
       may  be	used  to  wait for the co‐
       process to terminate.

       Since the coprocess is  created	as
       an asynchronous command, the coproc
       command	 always	 returns  success.
       The return status of a coprocess is
       the exit status of command.

   Shell Function Definitions
       A shell function is an object  that
       is called like a simple command and
       executes	 a compound command with a
       new set of  positional  parameters.
       Shell  functions	 are  declared	as
       follows:

       fname () compound-command [redirec‐
       tion]
       function fname [()] compound-com‐
       mand [redirection]
	      This  defines   a	  function
	      named  fname.   The reserved
	      word function  is	 optional.
	      If   the	function  reserved
	      word is supplied, the paren‐
	      theses  are  optional.   The
	      body  of the function is the
	      compound	  command     com‐
	      pound-command  (see Compound
	      Commands above).	That  com‐
	      mand  is	usually	 a list of
	      commands between	{  and	},
	      but   may	  be  any  command
	      listed under  Compound  Com‐
	      mands  above.   If the func‐
	      tion reserved word is  used,
	      but  the parentheses are not
	      supplied,	 the  braces   are
	      recommended.   compound-com‐
	      mand  is	executed  whenever
	      fname  is	 specified  as the
	      name of  a  simple  command.
	      When  in	posix  mode, fname
	      must be a valid  shell  name
	      and  may	not be the name of
	      one  of  the  POSIX  special
	      builtins.	  In default mode,
	      a function name can  be  any
	      unquoted	 shell	word  that
	      does  not	 contain  $.   Any
	      redirections  (see  REDIREC‐
	      TION below) specified when a
	      function is defined are per‐
	      formed when the function	is
	      executed.	  The  exit status
	      of a function definition	is
	      zero  unless  a syntax error
	      occurs or a  readonly  func‐
	      tion  with the same name al‐
	      ready  exists.   When   exe‐
	      cuted,  the exit status of a
	      function is the exit  status
	      of the last command executed
	      in the body.  (See FUNCTIONS
	      below.)

COMMENTS
       In  a  non-interactive shell, or an
       interactive shell in which the  in‐
       teractive_comments  option  to  the
       shopt builtin is enabled (see SHELL
       BUILTIN COMMANDS below), a word be‐
       ginning with # causes that word and
       all remaining  characters  on  that
       line to be ignored.  An interactive
       shell  without the interactive_com‐
       ments option enabled does not allow
       comments.  The interactive_comments
       option is on by default in interac‐
       tive shells.

QUOTING
       Quoting is used to remove the  spe‐
       cial  meaning of certain characters
       or words to the shell.  Quoting can
       be used to disable  special  treat‐
       ment  for  special  characters,	to
       prevent reserved words  from  being
       recognized  as such, and to prevent
       parameter expansion.

       Each of the  metacharacters  listed
       above under DEFINITIONS has special
       meaning	to  the	 shell and must be
       quoted if it is	to  represent  it‐
       self.

       When  the command history expansion
       facilities are being used (see HIS‐
       TORY EXPANSION below), the  history
       expansion   character,  usually	!,
       must be quoted to  prevent  history
       expansion.

       There are three quoting mechanisms:
       the    escape   character,   single
       quotes, and double quotes.

       A non-quoted backslash (\)  is  the
       escape character.  It preserves the
       literal value of the next character
       that follows, with the exception of
       <newline>.   If	a  \<newline> pair
       appears, and the backslash  is  not
       itself  quoted,	the  \<newline> is
       treated	as  a  line   continuation
       (that  is,  it  is removed from the
       input stream  and  effectively  ig‐
       nored).

       Enclosing   characters	in  single
       quotes preserves the literal  value
       of   each   character   within  the
       quotes.	A single quote may not oc‐
       cur  between  single  quotes,  even
       when preceded by a backslash.

       Enclosing   characters	in  double
       quotes preserves the literal  value
       of   all	  characters   within  the
       quotes, with the exception of $, `,
       \, and, when history  expansion	is
       enabled,	 !.   When the shell is in
       posix mode, the !  has  no  special
       meaning	within double quotes, even
       when history expansion is  enabled.
       The characters $ and ` retain their
       special	 meaning   within   double
       quotes.	The backslash retains  its
       special	meaning only when followed
       by one of the following characters:
       $, `, ", \, or <newline>.  A double
       quote may be quoted  within  double
       quotes by preceding it with a back‐
       slash.	If enabled, history expan‐
       sion will be performed unless an	 !
       appearing  in  double quotes is es‐
       caped using a backslash.	 The back‐
       slash preceding the !  is  not  re‐
       moved.

       The special parameters * and @ have
       special	 meaning  when	in  double
       quotes (see PARAMETERS below).

       Character  sequences  of	 the  form
       $'string'  are treated as a special
       variant of single quotes.  The  se‐
       quence	expands	 to  string,  with
       backslash-escaped   characters	in
       string replaced as specified by the
       ANSI  C standard.  Backslash escape
       sequences, if present, are  decoded
       as follows:
	      \a     alert (bell)
	      \b     backspace
	      \e
	      \E     an escape character
	      \f     form feed
	      \n     new line
	      \r     carriage return
	      \t     horizontal tab
	      \v     vertical tab
	      \\     backslash
	      \'     single quote
	      \"     double quote
	      \?     question mark
	      \nnn   the eight-bit charac‐
		     ter  whose	 value	is
		     the octal	value  nnn
		     (one  to  three octal
		     digits)
	      \xHH   the eight-bit charac‐
		     ter  whose	 value	is
		     the hexadecimal value
		     HH	 (one  or  two hex
		     digits)
	      \uHHHH the Unicode  (ISO/IEC
		     10646)	 character
		     whose  value  is  the
		     hexadecimal     value
		     HHHH (one to four hex
		     digits)
	      \UHHHHHHHH
		     the Unicode  (ISO/IEC
		     10646)	 character
		     whose  value  is  the
		     hexadecimal value HH‐
		     HHHHHH  (one to eight
		     hex digits)
	      \cx    a control-x character

       The  expanded  result  is   single-
       quoted,	as  if the dollar sign had
       not been present.

       A double-quoted string preceded	by
       a   dollar  sign	 ($"string")  will
       cause the string to  be	translated
       according  to  the  current locale.
       The gettext infrastructure performs
       the lookup and  translation,  using
       the LC_MESSAGES, TEXTDOMAINDIR, and
       TEXTDOMAIN shell variables.  If the
       current	locale	is  C or POSIX, if
       there are  no  translations  avail‐
       able,  or  if  the  string  is  not
       translated, the dollar sign is  ig‐
       nored.	This  is  a form of double
       quoting, so the string remains dou‐
       ble-quoted by default,  whether	or
       not  it is translated and replaced.
       If the noexpand_translation  option
       is enabled using the shopt builtin,
       translated   strings   are  single-
       quoted  instead	of  double-quoted.
       See  the description of shopt below
       under SHELLBUILTINCOMMANDS.

PARAMETERS
       A  parameter  is	 an  entity   that
       stores values.  It can be a name, a
       number, or one of the special char‐
       acters  listed  below under Special
       Parameters.  A variable is a  para‐
       meter  denoted  by a name.  A vari‐
       able has a value and zero  or  more
       attributes.    Attributes  are  as‐
       signed using  the  declare  builtin
       command (see declare below in SHELL
       BUILTIN COMMANDS).

       A  parameter  is set if it has been
       assigned a value.  The null  string
       is  a valid value.  Once a variable
       is set, it may be unset only by us‐
       ing the unset builtin command  (see
       SHELL BUILTIN COMMANDS below).

       A  variable may be assigned to by a
       statement of the form

	      name=[value]

       If value is not given, the variable
       is assigned the null  string.   All
       values undergo tilde expansion, pa‐
       rameter	 and  variable	expansion,
       command	substitution,	arithmetic
       expansion,  and	quote removal (see
       EXPANSION below).  If the  variable
       has its integer attribute set, then
       value is evaluated as an arithmetic
       expression even if the $((...)) ex‐
       pansion is not used (see Arithmetic
       Expansion  below).   Word splitting
       and pathname expansion are not per‐
       formed.	Assignment statements  may
       also  appear  as	 arguments  to the
       alias,  declare,	 typeset,  export,
       readonly,  and  local  builtin com‐
       mands (declaration commands).  When
       in posix mode, these  builtins  may
       appear  in  a  command after one or
       more  instances	of   the   command
       builtin and retain these assignment
       statement properties.

       In  the context where an assignment
       statement is assigning a value to a
       shell variable or array index,  the
       +=  operator  can be used to append
       to or add to the variable's  previ‐
       ous value.  This includes arguments
       to builtin commands such as declare
       that  accept  assignment statements
       (declaration commands).	When += is
       applied to a variable for which the
       integer	attribute  has	been  set,
       value is evaluated as an arithmetic
       expression  and	added to the vari‐
       able's current value, which is also
       evaluated.  When += is  applied	to
       an  array  variable  using compound
       assignment (see Arrays below),  the
       variable's  value  is not unset (as
       it is when using =), and new values
       are appended to the array beginning
       at one  greater	than  the  array's
       maximum	index (for indexed arrays)
       or added	 as  additional	 key-value
       pairs   in  an  associative  array.
       When  applied  to  a  string-valued
       variable, value is expanded and ap‐
       pended to the variable's value.

       A  variable  can	 be  assigned  the
       nameref attribute using the -n  op‐
       tion   to   the	declare	 or  local
       builtin commands (see the  descrip‐
       tions  of  declare and local below)
       to create a nameref, or a reference
       to another variable.   This  allows
       variables  to  be manipulated indi‐
       rectly.	Whenever the nameref vari‐
       able is	referenced,  assigned  to,
       unset,  or has its attributes modi‐
       fied (other than using or  changing
       the  nameref attribute itself), the
       operation is actually performed	on
       the   variable	specified  by  the
       nameref	 variable's   value.	 A
       nameref	is  commonly  used  within
       shell functions to refer to a vari‐
       able whose name is passed as an ar‐
       gument to the  function.	  For  in‐
       stance,	 if  a	variable  name	is
       passed to a shell function  as  its
       first argument, running
	      declare -n ref=$1
       inside	the   function	creates	 a
       nameref variable ref whose value is
       the variable  name  passed  as  the
       first argument.	References and as‐
       signments  to  ref,  and changes to
       its attributes, are treated as ref‐
       erences, assignments, and attribute
       modifications to the variable whose
       name was passed as $1.  If the con‐
       trol variable in a for loop has the
       nameref	attribute,  the	 list	of
       words  can be a list of shell vari‐
       ables, and a name reference will be
       established for each  word  in  the
       list, in turn, when the loop is ex‐
       ecuted.	 Array variables cannot be
       given the nameref attribute.   How‐
       ever,  nameref variables can refer‐
       ence  array  variables	and   sub‐
       scripted array variables.  Namerefs
       can be unset using the -n option to
       the  unset  builtin.  Otherwise, if
       unset is executed with the name	of
       a  nameref variable as an argument,
       the  variable  referenced  by   the
       nameref variable will be unset.

   Positional Parameters
       A positional parameter is a parame‐
       ter  denoted by one or more digits,
       other than the single digit 0.  Po‐
       sitional	 parameters  are  assigned
       from  the shell's arguments when it
       is invoked, and may  be	reassigned
       using the set builtin command.  Po‐
       sitional	 parameters may not be as‐
       signed to  with	assignment  state‐
       ments.	The  positional parameters
       are  temporarily	 replaced  when	 a
       shell  function	is  executed  (see
       FUNCTIONS below).

       When a  positional  parameter  con‐
       sisting of more than a single digit
       is expanded, it must be enclosed in
       braces (see EXPANSION below).

   Special Parameters
       The shell treats several parameters
       specially.   These  parameters  may
       only be referenced;  assignment	to
       them is not allowed.
       *      Expands  to  the	positional
	      parameters,  starting   from
	      one.   When the expansion is
	      not  within  double  quotes,
	      each   positional	 parameter
	      expands to a separate  word.
	      In contexts where it is per‐
	      formed, those words are sub‐
	      ject  to further word split‐
	      ting and pathname expansion.
	      When  the	 expansion  occurs
	      within double quotes, it ex‐
	      pands  to a single word with
	      the value of each	 parameter
	      separated by the first char‐
	      acter  of	 the  IFS  special
	      variable.	 That is, "$*"	is
	      equivalent  to  "$1c$2c...",
	      where c is the first charac‐
	      ter of the value of the  IFS
	      variable.	  If IFS is unset,
	      the parameters are separated
	      by spaces.  If IFS is  null,
	      the  parameters  are  joined
	      without intervening  separa‐
	      tors.
       @      Expands  to  the	positional
	      parameters,  starting   from
	      one.  In contexts where word
	      splitting is performed, this
	      expands  each positional pa‐
	      rameter to a separate  word;
	      if not within double quotes,
	      these  words  are subject to
	      word splitting.  In contexts
	      where word splitting is  not
	      performed, this expands to a
	      single  word with each posi‐
	      tional  parameter	 separated
	      by a space.  When the expan‐
	      sion  occurs  within  double
	      quotes, each  parameter  ex‐
	      pands  to	 a  separate word.
	      That is, "$@" is	equivalent
	      to  "$1"	"$2"  ...   If the
	      double-quoted expansion  oc‐
	      curs  within a word, the ex‐
	      pansion of the first parame‐
	      ter is joined with  the  be‐
	      ginning part of the original
	      word,  and  the expansion of
	      the last parameter is joined
	      with the last  part  of  the
	      original	word.	When there
	      are  no  positional  parame‐
	      ters,  "$@" and $@ expand to
	      nothing (i.e., they are  re‐
	      moved).
       #      Expands to the number of po‐
	      sitional parameters in deci‐
	      mal.
       ?      Expands  to  the exit status
	      of the  most  recently  exe‐
	      cuted foreground pipeline.
       -      Expands  to  the current op‐
	      tion flags as specified upon
	      invocation,   by	 the   set
	      builtin  command,	 or  those
	      set  by  the  shell   itself
	      (such as the -i option).
       $      Expands to the process ID of
	      the shell. In a subshell, it
	      expands to the process ID of
	      the  current  shell, not the
	      subshell.
       !      Expands to the process ID of
	      the job most recently placed
	      into the background, whether
	      executed as an  asynchronous
	      command	or  using  the	bg
	      builtin (see JOB CONTROL be‐
	      low).
       0      Expands to the name  of  the
	      shell or shell script.  This
	      is  set at shell initializa‐
	      tion.  If	 bash  is  invoked
	      with  a file of commands, $0
	      is set to the name  of  that
	      file.   If  bash	is started
	      with the -c option, then	$0
	      is set to the first argument
	      after  the string to be exe‐
	      cuted, if	 one  is  present.
	      Otherwise,  it is set to the
	      filename	used   to   invoke
	      bash,  as	 given by argument
	      zero.

   Shell Variables
       The following variables are set	by
       the shell:

       _      At shell startup, set to the
	      pathname	used to invoke the
	      shell or shell script  being
	      executed	as  passed  in the
	      environment   or	  argument
	      list.  Subsequently, expands
	      to  the last argument to the
	      previous simple command exe‐
	      cuted in the foreground, af‐
	      ter expansion.  Also set	to
	      the  full	 pathname  used to
	      invoke each command executed
	      and placed in  the  environ‐
	      ment  exported  to that com‐
	      mand.  When  checking  mail,
	      this   parameter	holds  the
	      name of the mail	file  cur‐
	      rently being checked.
       BASH   Expands to the full filename
	      used to invoke this instance
	      of bash.
       BASHOPTS
	      A	 colon-separated  list	of
	      enabled shell options.  Each
	      word in the list is a  valid
	      argument	for  the -s option
	      to the shopt builtin command
	      (see SHELL BUILTIN  COMMANDS
	      below).  The options appear‐
	      ing  in  BASHOPTS	 are those
	      reported as on by shopt.	If
	      this variable is in the  en‐
	      vironment	 when  bash starts
	      up, each shell option in the
	      list will be enabled  before
	      reading  any  startup files.
	      This variable is read-only.
       BASHPID
	      Expands to the process ID of
	      the  current  bash  process.
	      This  differs  from $$ under
	      certain circumstances,  such
	      as subshells that do not re‐
	      quire bash to be re-initial‐
	      ized.   Assignments to BASH‐
	      PID  have	 no  effect.	If
	      BASHPID  is  unset, it loses
	      its special properties, even
	      if it is subsequently reset.
       BASH_ALIASES
	      An associative  array  vari‐
	      able  whose  members  corre‐
	      spond to the  internal  list
	      of  aliases as maintained by
	      the alias builtin.  Elements
	      added to this  array  appear
	      in  the alias list; however,
	      unsetting	  array	  elements
	      currently	  does	not  cause
	      aliases to be  removed  from
	      the    alias    list.	If
	      BASH_ALIASES  is	unset,	it
	      loses  its  special  proper‐
	      ties, even if it	is  subse‐
	      quently reset.
       BASH_ARGC
	      An array variable whose val‐
	      ues  are the number of para‐
	      meters in each frame of  the
	      current  bash execution call
	      stack.  The number of  para‐
	      meters  to  the current sub‐
	      routine (shell  function	or
	      script  executed	with  . or
	      source) is at the top of the
	      stack.  When a subroutine is
	      executed, the number of  pa‐
	      rameters	passed	is  pushed
	      onto BASH_ARGC.	The  shell
	      sets  BASH_ARGC only when in
	      extended debugging mode (see
	      the   description	  of   the
	      extdebug option to the shopt
	      builtin	below).	   Setting
	      extdebug after the shell has
	      started to execute a script,
	      or referencing this variable
	      when extdebug  is	 not  set,
	      may  result  in inconsistent
	      values.
       BASH_ARGV
	      An array variable containing
	      all of the parameters in the
	      current bash execution  call
	      stack.   The final parameter
	      of the last subroutine  call
	      is  at the top of the stack;
	      the first parameter  of  the
	      initial  call is at the bot‐
	      tom.  When a  subroutine	is
	      executed,	  the	parameters
	      supplied	are  pushed   onto
	      BASH_ARGV.   The	shell sets
	      BASH_ARGV only when  in  ex‐
	      tended  debugging	 mode (see
	      the   description	  of   the
	      extdebug option to the shopt
	      builtin	below).	   Setting
	      extdebug after the shell has
	      started to execute a script,
	      or referencing this variable
	      when extdebug  is	 not  set,
	      may  result  in inconsistent
	      values.
       BASH_ARGV0
	      When referenced, this  vari‐
	      able  expands to the name of
	      the shell	 or  shell  script
	      (identical  to  $0;  see the
	      description of special para‐
	      meter 0 above).	Assignment
	      to   BASH_ARGV0  causes  the
	      value assigned  to  also	be
	      assigned	  to	$0.	If
	      BASH_ARGV0  is   unset,	it
	      loses  its  special  proper‐
	      ties, even if it	is  subse‐
	      quently reset.
       BASH_CMDS
	      An  associative  array vari‐
	      able  whose  members  corre‐
	      spond  to	 the internal hash
	      table of commands	 as  main‐
	      tained  by the hash builtin.
	      Elements added to this array
	      appear in	 the  hash  table;
	      however, unsetting array el‐
	      ements  currently	 does  not
	      cause command  names  to	be
	      removed from the hash table.
	      If  BASH_CMDS  is	 unset, it
	      loses  its  special  proper‐
	      ties,  even  if it is subse‐
	      quently reset.
       BASH_COMMAND
	      The command currently  being
	      executed or about to be exe‐
	      cuted,  unless  the shell is
	      executing a command  as  the
	      result  of  a trap, in which
	      case it is the command  exe‐
	      cuting  at  the  time of the
	      trap.   If  BASH_COMMAND	is
	      unset,  it loses its special
	      properties, even	if  it	is
	      subsequently reset.
       BASH_EXECUTION_STRING
	      The  command argument to the
	      -c invocation option.
       BASH_LINENO
	      An array variable whose mem‐
	      bers are the line numbers in
	      source files where each cor‐
	      responding member	 of  FUNC‐
	      NAME	 was	  invoked.
	      ${BASH_LINENO[$i]}  is   the
	      line  number  in	the source
	      file  (${BASH_SOURCE[$i+1]})
	      where   ${FUNCNAME[$i]}  was
	      called		       (or
	      ${BASH_LINENO[$i-1]} if ref‐
	      erenced within another shell
	      function).   Use	LINENO	to
	      obtain the current line num‐
	      ber.
       BASH_LOADABLES_PATH
	      A	 colon-separated  list	of
	      directories   in	which  the
	      shell looks for  dynamically
	      loadable	builtins specified
	      by the enable command.
       BASH_REMATCH
	      An array variable whose mem‐
	      bers are assigned by the	=~
	      binary  operator	to  the [[
	      conditional  command.    The
	      element  with index 0 is the
	      portion of the string match‐
	      ing the entire  regular  ex‐
	      pression.	  The element with
	      index n is  the  portion	of
	      the  string matching the nth
	      parenthesized subexpression.
       BASH_SOURCE
	      An array variable whose mem‐
	      bers are	the  source  file‐
	      names  where the correspond‐
	      ing shell function names	in
	      the  FUNCNAME array variable
	      are  defined.    The   shell
	      function	${FUNCNAME[$i]} is
	      defined	 in    the    file
	      ${BASH_SOURCE[$i]}       and
	      called		      from
	      ${BASH_SOURCE[$i+1]}.
       BASH_SUBSHELL
	      Incremented  by  one  within
	      each  subshell  or  subshell
	      environment  when	 the shell
	      begins executing in that en‐
	      vironment.    The	   initial
	      value  is	 0.   If BASH_SUB‐
	      SHELL is unset, it loses its
	      special properties, even	if
	      it is subsequently reset.
       BASH_VERSINFO
	      A	 readonly  array  variable
	      whose members  hold  version
	      information   for	 this  in‐
	      stance of bash.  The  values
	      assigned	to  the array mem‐
	      bers are as follows:
	      BASH_VERSINFO[0]	      The
				      ma‐
				      jor
				      ver‐
				      sion
				      num‐
				      ber
				      (the
				      re‐
				      lease).
	      BASH_VERSINFO[1]	      The
				      mi‐
				      nor
				      ver‐
				      sion
				      num‐
				      ber
				      (the
				      ver‐
				      sion).
	      BASH_VERSINFO[2]	      The
				      patch
				      level.
	      BASH_VERSINFO[3]	      The
				      build
				      ver‐
				      sion.
	      BASH_VERSINFO[4]	      The
				      re‐
				      lease
				      sta‐
				      tus
				      (e.g.,
				      beta1).
	      BASH_VERSINFO[5]	      The
				      value
				      of
				      MACHTYPE.
       BASH_VERSION
	      Expands to a string describ‐
	      ing the version of this  in‐
	      stance of bash.
       COMP_CWORD
	      An  index into ${COMP_WORDS}
	      of the word  containing  the
	      current	cursor	 position.
	      This variable  is	 available
	      only  in shell functions in‐
	      voked  by	 the  programmable
	      completion  facilities  (see
	      Programmable Completion  be‐
	      low).
       COMP_KEY
	      The  key	(or final key of a
	      key sequence) used to invoke
	      the current completion func‐
	      tion.
       COMP_LINE
	      The  current  command  line.
	      This  variable  is available
	      only in shell functions  and
	      external commands invoked by
	      the  programmable completion
	      facilities (see Programmable
	      Completion below).
       COMP_POINT
	      The  index  of  the  current
	      cursor  position relative to
	      the beginning of the current
	      command.	 If  the   current
	      cursor  position	is  at the
	      end of the current  command,
	      the  value  of this variable
	      is equal	to  ${#COMP_LINE}.
	      This  variable  is available
	      only in shell functions  and
	      external commands invoked by
	      the  programmable completion
	      facilities (see Programmable
	      Completion below).
       COMP_TYPE
	      Set to an integer value cor‐
	      responding to  the  type	of
	      completion   attempted  that
	      caused a completion function
	      to be called: TAB, for  nor‐
	      mal completion, ?, for list‐
	      ing  completions	after suc‐
	      cessive tabs, !, for listing
	      alternatives on partial word
	      completion, @, to list  com‐
	      pletions	if the word is not
	      unmodified, or %,	 for  menu
	      completion.   This  variable
	      is available only	 in  shell
	      functions	 and external com‐
	      mands invoked  by	 the  pro‐
	      grammable completion facili‐
	      ties  (see Programmable Com‐
	      pletion below).
       COMP_WORDBREAKS
	      The set of  characters  that
	      the  readline library treats
	      as word separators when per‐
	      forming word completion.	If
	      COMP_WORDBREAKS is unset, it
	      loses  its  special  proper‐
	      ties,  even  if it is subse‐
	      quently reset.
       COMP_WORDS
	      An array variable	 (see  Ar‐
	      rays  below)  consisting	of
	      the individual words in  the
	      current  command	line.  The
	      line is split into words	as
	      readline would split it, us‐
	      ing  COMP_WORDBREAKS  as de‐
	      scribed above.   This  vari‐
	      able  is	available  only in
	      shell functions  invoked	by
	      the  programmable completion
	      facilities (see Programmable
	      Completion below).
       COPROC An array variable	 (see  Ar‐
	      rays  below) created to hold
	      the  file	 descriptors   for
	      output  from and input to an
	      unnamed coprocess	 (see  Co‐
	      processes above).
       DIRSTACK
	      An  array	 variable (see Ar‐
	      rays below)  containing  the
	      current  contents of the di‐
	      rectory stack.   Directories
	      appear  in  the stack in the
	      order they are displayed	by
	      the dirs builtin.	 Assigning
	      to  members  of  this  array
	      variable may be used to mod‐
	      ify directories  already	in
	      the stack, but the pushd and
	      popd  builtins  must be used
	      to add and  remove  directo‐
	      ries.   Assignment  to  this
	      variable will not change the
	      current	 directory.	If
	      DIRSTACK	is unset, it loses
	      its special properties, even
	      if it is subsequently reset.
       EPOCHREALTIME
	      Each time this parameter	is
	      referenced,  it  expands	to
	      the number of seconds  since
	      the Unix Epoch (see time(3))
	      as  a  floating  point value
	      with micro-second	 granular‐
	      ity.	Assignments	to
	      EPOCHREALTIME  are  ignored.
	      If  EPOCHREALTIME	 is unset,
	      it loses its special proper‐
	      ties, even if it	is  subse‐
	      quently reset.
       EPOCHSECONDS
	      Each  time this parameter is
	      referenced,  it  expands	to
	      the  number of seconds since
	      the    Unix    Epoch    (see
	      time(3)).	   Assignments	to
	      EPOCHSECONDS  are	  ignored.
	      If EPOCHSECONDS is unset, it
	      loses  its  special  proper‐
	      ties, even if it	is  subse‐
	      quently reset.
       EUID   Expands	to  the	 effective
	      user ID of the current user,
	      initialized     at     shell
	      startup.	 This  variable is
	      readonly.
       FUNCNAME
	      An array variable containing
	      the names of all shell func‐
	      tions currently in the  exe‐
	      cution call stack.  The ele‐
	      ment  with  index	 0  is the
	      name of  any  currently-exe‐
	      cuting  shell function.  The
	      bottom-most element (the one
	      with the highest	index)	is
	      "main".	This  variable ex‐
	      ists only when a shell func‐
	      tion is executing.   Assign‐
	      ments  to	 FUNCNAME  have no
	      effect.  If FUNCNAME is  un‐
	      set,  it	loses  its special
	      properties, even	if  it	is
	      subsequently reset.

	      This  variable  can  be used
	      with     BASH_LINENO     and
	      BASH_SOURCE.   Each  element
	      of FUNCNAME has  correspond‐
	      ing  elements in BASH_LINENO
	      and BASH_SOURCE to  describe
	      the  call	 stack.	  For  in‐
	      stance, ${FUNCNAME[$i]}  was
	      called	from	the   file
	      ${BASH_SOURCE[$i+1]} at line
	      number   ${BASH_LINENO[$i]}.
	      The  caller builtin displays
	      the current call stack using
	      this information.
       GROUPS An array variable containing
	      the list of groups of  which
	      the  current  user is a mem‐
	      ber.  Assignments to  GROUPS
	      have  no	effect.	 If GROUPS
	      is unset, it loses its  spe‐
	      cial  properties, even if it
	      is subsequently reset.
       HISTCMD
	      The history number, or index
	      in the history list, of  the
	      current	command.   Assign‐
	      ments  to	 HISTCMD  are  ig‐
	      nored.  If HISTCMD is unset,
	      it loses its special proper‐
	      ties,  even  if it is subse‐
	      quently reset.
       HOSTNAME
	      Automatically  set  to   the
	      name of the current host.
       HOSTTYPE
	      Automatically   set   to	 a
	      string  that  uniquely   de‐
	      scribes  the type of machine
	      on which bash is	executing.
	      The default is system-depen‐
	      dent.
       LINENO Each  time this parameter is
	      referenced, the  shell  sub‐
	      stitutes	a  decimal  number
	      representing the current se‐
	      quential line number (start‐
	      ing with 1) within a  script
	      or  function.  When not in a
	      script  or   function,   the
	      value   substituted  is  not
	      guaranteed to be meaningful.
	      If LINENO is unset, it loses
	      its special properties, even
	      if it is subsequently reset.
       MACHTYPE
	      Automatically   set   to	 a
	      string  that fully describes
	      the  system  type	 on  which
	      bash  is	executing,  in the
	      standard	GNU   cpu-company-
	      system  format.  The default
	      is system-dependent.
       MAPFILE
	      An array variable	 (see  Ar‐
	      rays  below) created to hold
	      the text read by the mapfile
	      builtin  when  no	  variable
	      name is supplied.
       OLDPWD The  previous working direc‐
	      tory as set by the  cd  com‐
	      mand.
       OPTARG The value of the last option
	      argument	processed  by  the
	      getopts builtin command (see
	      SHELL BUILTIN  COMMANDS  be‐
	      low).
       OPTIND The  index of the next argu‐
	      ment to be processed by  the
	      getopts builtin command (see
	      SHELL  BUILTIN  COMMANDS be‐
	      low).
       OSTYPE Automatically   set   to	 a
	      string  that  describes  the
	      operating	 system	 on  which
	      bash  is executing.  The de‐
	      fault is system-dependent.
       PIPESTATUS
	      An array variable	 (see  Ar‐
	      rays   below)  containing	 a
	      list of exit  status  values
	      from  the	 processes  in the
	      most-recently-executed fore‐
	      ground pipeline  (which  may
	      contain  only  a single com‐
	      mand).
       PPID   The  process   ID	  of   the
	      shell's  parent.	This vari‐
	      able is readonly.
       PWD    The current  working  direc‐
	      tory  as	set by the cd com‐
	      mand.
       RANDOM Each time this parameter	is
	      referenced,  it expands to a
	      random integer between 0 and
	      32767.  Assigning a value to
	      RANDOM  initializes  (seeds)
	      the  sequence of random num‐
	      bers.  If RANDOM	is  unset,
	      it loses its special proper‐
	      ties,  even  if it is subse‐
	      quently reset.
       READLINE_ARGUMENT
	      Any numeric  argument  given
	      to  a  readline command that
	      was defined using "bind  -x"
	      (see  SHELL BUILTIN COMMANDS
	      below) when it was invoked.
       READLINE_LINE
	      The contents of the readline
	      line buffer,  for	 use  with
	      "bind -x" (see SHELL BUILTIN
	      COMMANDS below).
       READLINE_MARK
	      The  position  of	 the  mark
	      (saved insertion	point)	in
	      the  readline  line  buffer,
	      for use with "bind -x"  (see
	      SHELL  BUILTIN  COMMANDS be‐
	      low).   The  characters  be‐
	      tween  the  insertion  point
	      and  the	mark   are   often
	      called the region.
       READLINE_POINT
	      The  position  of the inser‐
	      tion point in  the  readline
	      line  buffer,  for  use with
	      "bind -x" (see SHELL BUILTIN
	      COMMANDS below).
       REPLY  Set to  the  line	 of  input
	      read  by	the  read  builtin
	      command  when  no	 arguments
	      are supplied.
       SECONDS
	      Each  time this parameter is
	      referenced,  it  expands	to
	      the  number of seconds since
	      shell  invocation.    If	 a
	      value  is	 assigned  to SEC‐
	      ONDS,  the  value	  returned
	      upon  subsequent	references
	      is  the  number  of  seconds
	      since  the  assignment  plus
	      the  value  assigned.    The
	      number  of  seconds at shell
	      invocation and  the  current
	      time  are	 always determined
	      by   querying   the   system
	      clock.  If SECONDS is unset,
	      it loses its special proper‐
	      ties,  even  if it is subse‐
	      quently reset.
       SHELLOPTS
	      A	 colon-separated  list	of
	      enabled shell options.  Each
	      word  in the list is a valid
	      argument for the	-o  option
	      to  the  set builtin command
	      (see SHELL BUILTIN  COMMANDS
	      below).  The options appear‐
	      ing  in  SHELLOPTS are those
	      reported as on  by  set  -o.
	      If  this	variable is in the
	      environment when bash starts
	      up, each shell option in the
	      list will be enabled  before
	      reading  any  startup files.
	      This variable is read-only.
       SHLVL  Incremented by one each time
	      an  instance  of	 bash	is
	      started.
       SRANDOM
	      This  variable  expands to a
	      32-bit pseudo-random  number
	      each  time it is referenced.
	      The random number	 generator
	      is  not  linear  on  systems
	      that support /dev/urandom or
	      arc4random, so each returned
	      number has  no  relationship
	      to the numbers preceding it.
	      The  random number generator
	      cannot be seeded, so assign‐
	      ments to this variable  have
	      no  effect.   If	SRANDOM is
	      unset, it loses its  special
	      properties,  even	 if  it is
	      subsequently reset.
       UID    Expands to the  user  ID	of
	      the  current  user, initial‐
	      ized at shell startup.  This
	      variable is readonly.

       The following variables are used by
       the shell.  In some cases, bash as‐
       signs a default value  to  a  vari‐
       able; these cases are noted below.

       BASH_COMPAT
	      The value is used to set the
	      shell's compatibility level.
	      See SHELL COMPATIBILITY MODE
	      below  for  a description of
	      the  various   compatibility
	      levels  and  their  effects.
	      The value may be	a  decimal
	      number (e.g., 4.2) or an in‐
	      teger (e.g., 42) correspond‐
	      ing  to the desired compati‐
	      bility level.  If	 BASH_COM‐
	      PAT  is  unset or set to the
	      empty string,  the  compati‐
	      bility  level  is set to the
	      default for the current ver‐
	      sion.  If BASH_COMPAT is set
	      to a value that is  not  one
	      of  the  valid compatibility
	      levels, the shell prints	an
	      error  message  and sets the
	      compatibility level  to  the
	      default for the current ver‐
	      sion.  The valid values cor‐
	      respond to the compatibility
	      levels described below under
	      SHELL   COMPATIBILITY  MODE.
	      For example, 4.2 and 42  are
	      valid values that correspond
	      to the compat42 shopt option
	      and  set	the  compatibility
	      level to	42.   The  current
	      version	is  also  a  valid
	      value.
       BASH_ENV
	      If  this	parameter  is  set
	      when  bash  is  executing	 a
	      shell script, its	 value	is
	      interpreted  as  a  filename
	      containing commands to  ini‐
	      tialize  the  shell,  as	in
	      ~/.bashrc.   The	value	of
	      BASH_ENV is subjected to pa‐
	      rameter  expansion,  command
	      substitution, and arithmetic
	      expansion before	being  in‐
	      terpreted	  as  a	 filename.
	      PATH is not used	to  search
	      for the resultant filename.
       BASH_XTRACEFD
	      If  set to an integer corre‐
	      sponding to a valid file de‐
	      scriptor,	 bash  will  write
	      the  trace  output generated
	      when set -x  is  enabled	to
	      that  file  descriptor.  The
	      file  descriptor	is  closed
	      when  BASH_XTRACEFD is unset
	      or  assigned  a  new  value.
	      Unsetting	 BASH_XTRACEFD	or
	      assigning	  it   the   empty
	      string causes the trace out‐
	      put  to be sent to the stan‐
	      dard error.  Note that  set‐
	      ting BASH_XTRACEFD to 2 (the
	      standard error file descrip‐
	      tor)  and	 then unsetting it
	      will result in the  standard
	      error being closed.
       CDPATH The  search  path for the cd
	      command.	This is	 a  colon-
	      separated	 list  of directo‐
	      ries  in	which  the   shell
	      looks for destination direc‐
	      tories  specified	 by the cd
	      command.	A sample value	is
	      ".:~:/usr".
       CHILD_MAX
	      Set  the	number	of  exited
	      child status values for  the
	      shell   to  remember.   Bash
	      will not allow this value to
	      be decreased below a  POSIX-
	      mandated	minimum, and there
	      is  a  maximum  value  (cur‐
	      rently  8192)  that this may
	      not  exceed.   The   minimum
	      value is system-dependent.
       COLUMNS
	      Used  by the select compound
	      command  to  determine   the
	      terminal width when printing
	      selection	 lists.	 Automati‐
	      cally set if  the	 checkwin‐
	      size option is enabled or in
	      an  interactive  shell  upon
	      receipt of a SIGWINCH.
       COMPREPLY
	      An array variable from which
	      bash reads the possible com‐
	      pletions	generated   by	 a
	      shell  function  invoked	by
	      the programmable	completion
	      facility	(see  Programmable
	      Completion below).  Each ar‐
	      ray  element  contains   one
	      possible completion.
       EMACS  If  bash finds this variable
	      in the environment when  the
	      shell starts with value "t",
	      it assumes that the shell is
	      running  in  an  Emacs shell
	      buffer  and  disables   line
	      editing.
       ENV    Expanded	and executed simi‐
	      larly to BASH_ENV (see INVO‐
	      CATION above) when an inter‐
	      active shell is  invoked	in
	      posix mode.
       EXECIGNORE
	      A	 colon-separated  list	of
	      shell patterns (see  Pattern
	      Matching)	 defining the list
	      of filenames to  be  ignored
	      by   command   search  using
	      PATH.   Files   whose   full
	      pathnames match one of these
	      patterns	are not considered
	      executable  files	 for   the
	      purposes	of  completion and
	      command execution	 via  PATH
	      lookup.	This  does not af‐
	      fect the behavior of the	[,
	      test, and [[ commands.  Full
	      pathnames	  in  the  command
	      hash table are  not  subject
	      to   EXECIGNORE.	 Use  this
	      variable	to  ignore  shared
	      library  files that have the
	      executable bit set, but  are
	      not  executable  files.  The
	      pattern matching honors  the
	      setting of the extglob shell
	      option.
       FCEDIT The  default  editor for the
	      fc builtin command.
       FIGNORE
	      A	 colon-separated  list	of
	      suffixes to ignore when per‐
	      forming  filename completion
	      (see  READLINE  below).	 A
	      filename	   whose    suffix
	      matches one of  the  entries
	      in  FIGNORE is excluded from
	      the list	of  matched  file‐
	      names.   A  sample  value is
	      ".o:~"  (Quoting	is  needed
	      when  assigning  a  value to
	      this  variable,  which  con‐
	      tains tildes).
       FUNCNEST
	      If  set  to  a numeric value
	      greater than  0,	defines	 a
	      maximum	function   nesting
	      level.  Function invocations
	      that  exceed  this   nesting
	      level will cause the current
	      command to abort.
       GLOBIGNORE
	      A	 colon-separated  list	of
	      patterns defining the set of
	      file names to be ignored	by
	      pathname	expansion.   If	 a
	      file name matched by a path‐
	      name expansion pattern  also
	      matches  one of the patterns
	      in GLOBIGNORE, it is removed
	      from the list of matches.
       HISTCONTROL
	      A	 colon-separated  list	of
	      values  controlling how com‐
	      mands are saved on the  his‐
	      tory  list.   If the list of
	      values includes ignorespace,
	      lines  which  begin  with	 a
	      space   character	  are  not
	      saved in the  history  list.
	      A value of ignoredups causes
	      lines  matching the previous
	      history  entry  to  not	be
	      saved.   A  value of ignore‐
	      both   is	  shorthand    for
	      ignorespace  and ignoredups.
	      A value of erasedups  causes
	      all  previous lines matching
	      the current line to  be  re‐
	      moved  from the history list
	      before that line	is  saved.
	      Any  value  not in the above
	      list is ignored.	 If  HIST‐
	      CONTROL  is  unset,  or does
	      not include a  valid  value,
	      all  lines read by the shell
	      parser are saved on the his‐
	      tory list,  subject  to  the
	      value  of	 HISTIGNORE.   The
	      second and subsequent  lines
	      of   a  multi-line  compound
	      command are not tested,  and
	      are added to the history re‐
	      gardless	of  the	 value	of
	      HISTCONTROL.
       HISTFILE
	      The  name	 of  the  file	in
	      which   command  history	is
	      saved (see  HISTORY  below).
	      The    default	value	is
	      ~/.bash_history.	If  unset,
	      the  command  history is not
	      saved when a shell exits.
       HISTFILESIZE
	      The maximum number of  lines
	      contained	  in  the  history
	      file.  When this variable is
	      assigned a value,	 the  his‐
	      tory  file  is truncated, if
	      necessary,  to  contain	no
	      more  than  that	number	of
	      lines by removing the oldest
	      entries.	The  history  file
	      is  also	truncated  to this
	      size after writing it when a
	      shell exits.  If	the  value
	      is  0,  the  history file is
	      truncated	 to   zero   size.
	      Non-numeric  values  and nu‐
	      meric values less than  zero
	      inhibit	truncation.    The
	      shell sets the default value
	      to the value of HISTSIZE af‐
	      ter  reading   any   startup
	      files.
       HISTIGNORE
	      A	 colon-separated  list	of
	      patterns	used   to   decide
	      which  command  lines should
	      be  saved	 on  the   history
	      list.   Each  pattern is an‐
	      chored at the  beginning	of
	      the  line and must match the
	      complete line  (no  implicit
	      `*' is appended).	 Each pat‐
	      tern  is	tested against the
	      line after the checks speci‐
	      fied by HISTCONTROL are  ap‐
	      plied.   In  addition to the
	      normal shell pattern  match‐
	      ing  characters, `&' matches
	      the previous  history  line.
	      `&'  may	be escaped using a
	      backslash; the backslash	is
	      removed  before attempting a
	      match.  The second and  sub‐
	      sequent  lines  of  a multi-
	      line  compound  command  are
	      not tested, and are added to
	      the  history  regardless	of
	      the  value  of   HISTIGNORE.
	      The  pattern matching honors
	      the setting of  the  extglob
	      shell option.
       HISTSIZE
	      The  number  of  commands to
	      remember in the command his‐
	      tory  (see  HISTORY  below).
	      If  the value is 0, commands
	      are not saved in the history
	      list.  Numeric  values  less
	      than  zero  result  in every
	      command being saved  on  the
	      history  list  (there  is no
	      limit).  The shell sets  the
	      default  value  to 500 after
	      reading any startup files.
       HISTTIMEFORMAT
	      If this variable is set  and
	      not  null, its value is used
	      as a format string for strf‐
	      time(3) to  print	 the  time
	      stamp  associated	 with each
	      history entry  displayed	by
	      the   history  builtin.	If
	      this variable is	set,  time
	      stamps  are  written  to the
	      history file so they may	be
	      preserved	 across shell ses‐
	      sions.  This uses	 the  his‐
	      tory  comment  character	to
	      distinguish timestamps  from
	      other history lines.
       HOME   The  home	 directory  of the
	      current  user;  the  default
	      argument	for the cd builtin
	      command.	The value of  this
	      variable	is  also used when
	      performing tilde expansion.
       HOSTFILE
	      Contains the name of a  file
	      in   the	 same	format	as
	      /etc/hosts  that	should	be
	      read when the shell needs to
	      complete	a  hostname.   The
	      list  of	possible  hostname
	      completions  may	be changed
	      while the shell is  running;
	      the  next time hostname com‐
	      pletion is  attempted  after
	      the  value  is changed, bash
	      adds the contents of the new
	      file to the  existing  list.
	      If  HOSTFILE is set, but has
	      no value, or does not name a
	      readable file, bash attempts
	      to read /etc/hosts to obtain
	      the list of  possible  host‐
	      name    completions.    When
	      HOSTFILE is unset, the host‐
	      name list is cleared.
       IFS    The Internal Field Separator
	      that is used for word split‐
	      ting after expansion and	to
	      split  lines into words with
	      the  read	 builtin  command.
	      The    default	value	is
	      ``<space><tab><newline>''.
       IGNOREEOF
	      Controls the  action  of	an
	      interactive shell on receipt
	      of  an  EOF character as the
	      sole  input.   If	 set,  the
	      value  is the number of con‐
	      secutive	 EOF	characters
	      which  must  be typed as the
	      first characters on an input
	      line before bash exits.	If
	      the variable exists but does
	      not have a numeric value, or
	      has  no  value,  the default
	      value is 10.  If it does not
	      exist, EOF signifies the end
	      of input to the shell.
       INPUTRC
	      The filename for	the  read‐
	      line  startup file, overrid‐
	      ing the default of  ~/.inpu‐
	      trc (see READLINE below).
       INSIDE_EMACS
	      If  this variable appears in
	      the  environment	when   the
	      shell  starts,  bash assumes
	      that it is running inside an
	      Emacs shell buffer  and  may
	      disable  line  editing,  de‐
	      pending  on  the	value	of
	      TERM.
       LANG   Used to determine the locale
	      category	for  any  category
	      not  specifically	  selected
	      with   a	variable  starting
	      with LC_.
       LC_ALL This variable overrides  the
	      value  of LANG and any other
	      LC_  variable  specifying	 a
	      locale category.
       LC_COLLATE
	      This variable determines the
	      collation	 order	used  when
	      sorting the results of path‐
	      name expansion,  and  deter‐
	      mines  the behavior of range
	      expressions,     equivalence
	      classes,	and  collating se‐
	      quences within pathname  ex‐
	      pansion  and  pattern match‐
	      ing.
       LC_CTYPE
	      This variable determines the
	      interpretation of characters
	      and the behavior of  charac‐
	      ter  classes within pathname
	      expansion and pattern match‐
	      ing.
       LC_MESSAGES
	      This variable determines the
	      locale  used  to	 translate
	      double-quoted  strings  pre‐
	      ceded by a $.
       LC_NUMERIC
	      This variable determines the
	      locale  category	used   for
	      number formatting.
       LC_TIME
	      This variable determines the
	      locale   category	 used  for
	      data and time formatting.
       LINES  Used by the select  compound
	      command	to  determine  the
	      column length  for  printing
	      selection	 lists.	 Automati‐
	      cally set if  the	 checkwin‐
	      size option is enabled or in
	      an  interactive  shell  upon
	      receipt of a SIGWINCH.
       MAIL   If this parameter is set	to
	      a file or directory name and
	      the MAILPATH variable is not
	      set,  bash  informs the user
	      of the arrival  of  mail	in
	      the    specified	 file	or
	      Maildir-format directory.
       MAILCHECK
	      Specifies how often (in sec‐
	      onds) bash checks for  mail.
	      The  default  is 60 seconds.
	      When it is time to check for
	      mail, the shell does so  be‐
	      fore  displaying the primary
	      prompt.  If this variable is
	      unset, or	 set  to  a  value
	      that is not a number greater
	      than  or	equal to zero, the
	      shell disables  mail  check‐
	      ing.
       MAILPATH
	      A	 colon-separated  list	of
	      filenames to be checked  for
	      mail.   The  message  to	be
	      printed when mail arrives in
	      a	 particular  file  may	be
	      specified	 by separating the
	      filename	from  the  message
	      with  a  `?'.   When used in
	      the text of the message,	$_
	      expands  to  the name of the
	      current mailfile.	 Example:
	      MAIL‐
	      PATH='/var/mail/bfox?"You
	      have  mail":~/shell-mail?"$_
	      has mail!"'
	      Bash  can	 be  configured to
	      supply a default	value  for
	      this  variable  (there is no
	      value by default),  but  the
	      location	of  the	 user mail
	      files that it uses is system
	      dependent		    (e.g.,
	      /var/mail/$USER).
       OPTERR If  set to the value 1, bash
	      displays error messages gen‐
	      erated   by   the	   getopts
	      builtin  command	(see SHELL
	      BUILTIN	COMMANDS   below).
	      OPTERR  is  initialized to 1
	      each time the shell  is  in‐
	      voked  or	 a shell script is
	      executed.
       PATH   The  search  path	 for  com‐
	      mands.   It is a colon-sepa‐
	      rated list of directories in
	      which the	 shell	looks  for
	      commands (see COMMAND EXECU‐
	      TION  below).  A zero-length
	      (null) directory name in the
	      value of PATH indicates  the
	      current  directory.   A null
	      directory name may appear as
	      two adjacent colons,  or	as
	      an   initial   or	  trailing
	      colon.  The default path	is
	      system-dependent, and is set
	      by the administrator who in‐
	      stalls bash.  A common value
	      is ``/usr/local/bin:/usr/lo‐
	      cal/sbin:/usr/bin:/usr/sbin:
	      /bin:/sbin''.
       POSIXLY_CORRECT
	      If  this	variable is in the
	      environment    when     bash
	      starts,	the  shell  enters
	      posix  mode  before  reading
	      the startup files, as if the
	      --posix	invocation  option
	      had been supplied.  If it is
	      set while the shell is  run‐
	      ning,   bash  enables  posix
	      mode, as if the command  set
	      -o  posix had been executed.
	      When the shell enters  posix
	      mode,  it sets this variable
	      if it was not already set.
       PROMPT_COMMAND
	      If this variable is set, and
	      is an array,  the	 value	of
	      each set element is executed
	      as  a command prior to issu‐
	      ing each primary prompt.	If
	      this is set but not an array
	      variable, its value is  used
	      as  a command to execute in‐
	      stead.
       PROMPT_DIRTRIM
	      If set to a  number  greater
	      than zero, the value is used
	      as  the  number  of trailing
	      directory components to  re‐
	      tain  when  expanding the \w
	      and \W prompt string escapes
	      (see    PROMPTING	   below).
	      Characters  removed  are re‐
	      placed with an ellipsis.
       PS0    The value of this	 parameter
	      is  expanded  (see PROMPTING
	      below) and displayed by  in‐
	      teractive shells after read‐
	      ing a command and before the
	      command is executed.
       PS1    The  value of this parameter
	      is expanded  (see	 PROMPTING
	      below)  and used as the pri‐
	      mary prompt string.  The de‐
	      fault value is ``\s-\v\$ ''.
       PS2    The value of this	 parameter
	      is  expanded as with PS1 and
	      used as the secondary prompt
	      string.  The default is  ``>
	      ''.
       PS3    The  value of this parameter
	      is used as  the  prompt  for
	      the   select   command  (see
	      SHELL GRAMMAR above).
       PS4    The value of this	 parameter
	      is  expanded as with PS1 and
	      the value is printed  before
	      each  command  bash displays
	      during an	 execution  trace.
	      The  first  character of the
	      expanded	value  of  PS4	is
	      replicated  multiple  times,
	      as  necessary,  to  indicate
	      multiple	levels of indirec‐
	      tion.  The  default  is  ``+
	      ''.
       SHELL  This variable expands to the
	      full  pathname to the shell.
	      If it is not  set	 when  the
	      shell  starts,  bash assigns
	      to it the full  pathname	of
	      the   current  user's  login
	      shell.
       TIMEFORMAT
	      The value of this	 parameter
	      is  used	as a format string
	      specifying  how  the  timing
	      information   for	 pipelines
	      prefixed with the	 time  re‐
	      served  word  should be dis‐
	      played.  The % character in‐
	      troduces an escape  sequence
	      that  is	expanded to a time
	      value or other  information.
	      The   escape  sequences  and
	      their meanings are  as  fol‐
	      lows;  the braces denote op‐
	      tional portions.
	      %%	A literal %.
	      %[p][l]R	The  elapsed  time
			in seconds.
	      %[p][l]U	The  number of CPU
			seconds	 spent	in
			user mode.
	      %[p][l]S	The  number of CPU
			seconds	 spent	in
			system mode.
	      %P	The  CPU  percent‐
			age,  computed	as
			(%U + %S) / %R.

	      The  optional  p	is a digit
	      specifying  the	precision,
	      the   number  of	fractional
	      digits   after   a   decimal
	      point.   A value of 0 causes
	      no decimal point or fraction
	      to be output.  At most three
	      places  after  the   decimal
	      point may be specified; val‐
	      ues  of p greater than 3 are
	      changed to 3.  If p  is  not
	      specified,  the  value  3 is
	      used.

	      The optional l  specifies	 a
	      longer   format,	 including
	      minutes,	 of    the    form
	      MMmSS.FFs.   The	value of p
	      determines  whether  or  not
	      the fraction is included.

	      If this variable is not set,
	      bash  acts  as if it had the
	      value
	      $'\nreal\t%3lR\nuser\t%3lU\nsys\t%3lS'.
	      If the  value  is	 null,	no
	      timing  information  is dis‐
	      played.  A trailing  newline
	      is  added	 when  the  format
	      string is displayed.
       TMOUT  If set to	 a  value  greater
	      than  zero, TMOUT is treated
	      as the default  timeout  for
	      the  read	 builtin.  The se‐
	      lect command  terminates	if
	      input  does not arrive after
	      TMOUT seconds when input	is
	      coming  from a terminal.	In
	      an  interactive  shell,  the
	      value  is interpreted as the
	      number of	 seconds  to  wait
	      for  a  line  of input after
	      issuing the primary  prompt.
	      Bash  terminates after wait‐
	      ing for that number of  sec‐
	      onds  if	a complete line of
	      input does not arrive.
       TMPDIR If set, bash uses its  value
	      as  the  name of a directory
	      in which bash creates tempo‐
	      rary files for  the  shell's
	      use.
       auto_resume
	      This  variable  controls how
	      the shell interacts with the
	      user and	job  control.	If
	      this variable is set, single
	      word simple commands without
	      redirections  are treated as
	      candidates for resumption of
	      an  existing  stopped   job.
	      There  is	 no  ambiguity al‐
	      lowed; if there is more than
	      one job beginning	 with  the
	      string  typed,  the job most
	      recently	accessed  is   se‐
	      lected.	 The   name  of	 a
	      stopped job,  in	this  con‐
	      text,  is	 the  command line
	      used to start it.	 If set to
	      the value exact, the  string
	      supplied must match the name
	      of a stopped job exactly; if
	      set to substring, the string
	      supplied	needs  to  match a
	      substring of the name  of	 a
	      stopped  job.  The substring
	      value provides functionality
	      analogous	 to  the  %?   job
	      identifier  (see JOB CONTROL
	      below).  If set to any other
	      value, the  supplied  string
	      must   be	  a  prefix  of	 a
	      stopped  job's  name;   this
	      provides functionality anal‐
	      ogous  to	 the  %string  job
	      identifier.
       histchars
	      The two or three	characters
	      which control history expan‐
	      sion  and	 tokenization (see
	      HISTORY  EXPANSION   below).
	      The  first  character is the
	      history expansion character,
	      the character which  signals
	      the  start  of a history ex‐
	      pansion, normally `!'.   The
	      second   character   is  the
	      quick  substitution  charac‐
	      ter, which is used as short‐
	      hand for re-running the pre‐
	      vious  command entered, sub‐
	      stituting one string for an‐
	      other in the  command.   The
	      default  is  `^'.	  The  op‐
	      tional  third  character	is
	      the  character  which  indi‐
	      cates that the remainder	of
	      the  line	 is a comment when
	      found as the first character
	      of  a  word,  normally  `#'.
	      The  history comment charac‐
	      ter causes history substitu‐
	      tion to be skipped  for  the
	      remaining words on the line.
	      It   does	  not  necessarily
	      cause the	 shell	parser	to
	      treat  the  rest of the line
	      as a comment.

   Arrays
       Bash provides  one-dimensional  in‐
       dexed  and  associative array vari‐
       ables.  Any variable may be used as
       an  indexed  array;   the   declare
       builtin	will explicitly declare an
       array.  There is no  maximum  limit
       on  the	size  of an array, nor any
       requirement that members be indexed
       or assigned contiguously.   Indexed
       arrays  are  referenced using inte‐
       gers (including arithmetic  expres‐
       sions) and are zero-based; associa‐
       tive  arrays  are  referenced using
       arbitrary strings.   Unless  other‐
       wise  noted,  indexed array indices
       must be non-negative integers.

       An indexed array is  created  auto‐
       matically  if  any  variable is as‐
       signed	to   using   the    syntax
       name[subscript]=value.	 The  sub‐
       script is treated as an	arithmetic
       expression  that must evaluate to a
       number.	To explicitly  declare	an
       indexed	array, use declare -a name
       (see SHELL BUILTIN COMMANDS below).
       declare -a name[subscript] is  also
       accepted; the subscript is ignored.

       Associative  arrays are created us‐
       ing declare -A name.

       Attributes may be specified for	an
       array  variable	using  the declare
       and readonly  builtins.	 Each  at‐
       tribute	applies	 to all members of
       an array.

       Arrays are assigned to  using  com‐
       pound   assignments   of	 the  form
       name=(value1  ...  valuen),   where
       each value may be of the form [sub‐
       script]=string.	 Indexed array as‐
       signments do not	 require  anything
       but string.  Each value in the list
       is expanded using all the shell ex‐
       pansions	 described below under EX‐
       PANSION.	 When assigning to indexed
       arrays, if  the	optional  brackets
       and  subscript  are  supplied, that
       index is assigned to; otherwise the
       index of the  element  assigned	is
       the  last  index assigned to by the
       statement   plus	  one.	  Indexing
       starts at zero.

       When  assigning	to  an associative
       array, the words in a compound  as‐
       signment	 may  be either assignment
       statements, for which the subscript
       is required, or	a  list	 of  words
       that  is	 interpreted as a sequence
       of  alternating	keys  and  values:
       name=(	key1  value1  key2  value2
       ...).  These  are  treated  identi‐
       cally   to   name=(   [key1]=value1
       [key2]=value2 ...).  The first word
       in the list determines how the  re‐
       maining	words are interpreted; all
       assignments in a list  must  be	of
       the    same   type.    When   using
       key/value pairs, the keys  may  not
       be  missing or empty; a final miss‐
       ing value is treated like the empty
       string.

       This syntax is also accepted by the
       declare builtin.	 Individual  array
       elements	 may  be assigned to using
       the  name[subscript]=value   syntax
       introduced  above.   When assigning
       to an indexed  array,  if  name	is
       subscripted  by	a negative number,
       that number is interpreted as rela‐
       tive to one greater than the  maxi‐
       mum  index of name, so negative in‐
       dices count back from  the  end	of
       the  array, and an index of -1 ref‐
       erences the last element.

       The += operator will append  to	an
       array variable when assigning using
       the compound assignment syntax; see
       PARAMETERS above.

       Any element of an array may be ref‐
       erenced	using  ${name[subscript]}.
       The braces are  required	 to  avoid
       conflicts  with pathname expansion.
       If subscript is @ or  *,	 the  word
       expands	to  all	 members  of name.
       These subscripts differ	only  when
       the   word  appears  within  double
       quotes.	If  the	 word  is  double-
       quoted,	${name[*]}  expands  to	 a
       single word with the value of  each
       array member separated by the first
       character  of the IFS special vari‐
       able, and ${name[@]}  expands  each
       element of name to a separate word.
       When  there  are	 no array members,
       ${name[@]} expands to nothing.	If
       the  double-quoted expansion occurs
       within a word, the expansion of the
       first parameter is joined with  the
       beginning   part	 of  the  original
       word, and the expansion of the last
       parameter is joined with	 the  last
       part of the original word.  This is
       analogous  to  the expansion of the
       special parameters  *  and  @  (see
       Special	    Parameters	   above).
       ${#name[subscript]} expands to  the
       length  of  ${name[subscript]}.	If
       subscript is * or @, the	 expansion
       is  the	number	of elements in the
       array.  If the  subscript  used	to
       reference  an element of an indexed
       array evaluates to  a  number  less
       than  zero,  it	is  interpreted as
       relative to one	greater	 than  the
       maximum index of the array, so neg‐
       ative  indices  count back from the
       end of the array, and an	 index	of
       -1 references the last element.

       Referencing an array variable with‐
       out  a  subscript  is equivalent to
       referencing the array with  a  sub‐
       script  of  0.	Any reference to a
       variable using a valid subscript is
       legal, and bash will create an  ar‐
       ray if necessary.

       An array variable is considered set
       if  a subscript has been assigned a
       value.  The null string is a  valid
       value.

       It  is  possible to obtain the keys
       (indices) of an array  as  well	as
       the    values.	 ${!name[@]}   and
       ${!name[*]} expand to  the  indices
       assigned	 in  array  variable name.
       The treatment when in double quotes
       is similar to the expansion of  the
       special	parameters  @ and * within
       double quotes.

       The unset builtin is  used  to  de‐
       stroy   arrays.	  unset	 name[sub‐
       script] destroys the array  element
       at  index  subscript,  for both in‐
       dexed and associative arrays.  Neg‐
       ative subscripts to indexed  arrays
       are interpreted as described above.
       Unsetting  the  last  element of an
       array variable does not	unset  the
       variable.   unset  name, where name
       is an array, removes the entire ar‐
       ray.  unset name[subscript],  where
       subscript  is  * or @, behaves dif‐
       ferently depending on whether  name
       is an indexed or associative array.
       If  name	 is  an associative array,
       this unsets the element	with  sub‐
       script  *  or @.	 If name is an in‐
       dexed array, unset removes  all	of
       the  elements  but  does not remove
       the array itself.

       When using a variable name  with	 a
       subscript  as an argument to a com‐
       mand, such as with  unset,  without
       using the word expansion syntax de‐
       scribed above, the argument is sub‐
       ject  to	 pathname  expansion.	If
       pathname expansion is not  desired,
       the argument should be quoted.

       The  declare,  local,  and readonly
       builtins each accept a -a option to
       specify an indexed array and  a	-A
       option  to  specify  an associative
       array.  If both	options	 are  sup‐
       plied,  -A  takes  precedence.  The
       read builtin accepts a -a option to
       assign a list of	 words	read  from
       the  standard  input  to	 an array.
       The set and declare  builtins  dis‐
       play array values in a way that al‐
       lows  them  to be reused as assign‐
       ments.

EXPANSION
       Expansion is performed on the  com‐
       mand  line  after it has been split
       into words.  There are seven  kinds
       of  expansion  performed: brace ex‐
       pansion, tilde expansion, parameter
       and  variable  expansion,   command
       substitution, arithmetic expansion,
       word splitting, and pathname expan‐
       sion.

       The  order  of expansions is: brace
       expansion; tilde expansion, parame‐
       ter and variable expansion,  arith‐
       metic  expansion,  and command sub‐
       stitution (done in a  left-to-right
       fashion); word splitting; and path‐
       name expansion.

       On  systems  that  can  support it,
       there is	 an  additional	 expansion
       available:   process  substitution.
       This is performed at the same  time
       as  tilde, parameter, variable, and
       arithmetic  expansion  and  command
       substitution.

       After  these  expansions	 are  per‐
       formed, quote characters present in
       the original word are  removed  un‐
       less  they  have	 been quoted them‐
       selves (quote removal).

       Only brace expansion,  word  split‐
       ting,  and  pathname  expansion can
       increase the number of words of the
       expansion; other expansions  expand
       a  single  word	to  a single word.
       The only exceptions to this are the
       expansions     of     "$@"      and
       "${name[@]}",  and,  in most cases,
       $*  and	${name[*]}  as	 explained
       above (see PARAMETERS).

   Brace Expansion
       Brace  expansion	 is a mechanism by
       which arbitrary strings may be gen‐
       erated.	This mechanism is  similar
       to   pathname  expansion,  but  the
       filenames generated need not exist.
       Patterns to be brace expanded  take
       the  form  of an optional preamble,
       followed	 by  either  a	series	of
       comma-separated	strings	 or  a se‐
       quence expression between a pair of
       braces,	followed  by  an  optional
       postscript.   The  preamble is pre‐
       fixed  to  each	string	 contained
       within  the  braces,  and the post‐
       script is then appended to each re‐
       sulting string, expanding  left	to
       right.

       Brace  expansions  may  be  nested.
       The results of each expanded string
       are not sorted; left to right order
       is   preserved.	   For	  example,
       a{d,c,b}e  expands  into	 `ade  ace
       abe'.

       A  sequence  expression	takes  the
       form  {x..y[..incr]}, where x and y
       are either integers or single  let‐
       ters,  and incr, an optional incre‐
       ment, is an integer.  When integers
       are supplied,  the  expression  ex‐
       pands  to each number between x and
       y,  inclusive.	Supplied  integers
       may  be	prefixed  with	0 to force
       each term to have the  same  width.
       When  either  x	or y begins with a
       zero, the shell attempts	 to  force
       all  generated terms to contain the
       same number of digits, zero-padding
       where necessary.	 When letters  are
       supplied, the expression expands to
       each   character	 lexicographically
       between x and y,	 inclusive,  using
       the  default  C	locale.	 Note that
       both x and y must be  of	 the  same
       type (integer or letter).  When the
       increment  is  supplied, it is used
       as  the	difference  between   each
       term.   The  default increment is 1
       or -1 as appropriate.

       Brace expansion is performed before
       any other expansions, and any char‐
       acters special to other	expansions
       are preserved in the result.  It is
       strictly	 textual.   Bash  does not
       apply any syntactic  interpretation
       to  the context of the expansion or
       the text between the braces.

       A correctly-formed brace	 expansion
       must  contain  unquoted opening and
       closing braces, and  at	least  one
       unquoted	 comma or a valid sequence
       expression.  Any incorrectly formed
       brace expansion is left	unchanged.
       A { or , may be quoted with a back‐
       slash  to prevent its being consid‐
       ered part of  a	brace  expression.
       To  avoid  conflicts with parameter
       expansion, the  string  ${  is  not
       considered  eligible  for brace ex‐
       pansion, and inhibits brace  expan‐
       sion until the closing }.

       This construct is typically used as
       shorthand when the common prefix of
       the  strings  to	 be  generated	is
       longer than in the above example:

	      mkdir		  /usr/lo‐
	      cal/src/bash/{old,new,dist,bugs}
       or
	      chown		      root
	      /usr/{ucb/{ex,edit},lib/{ex?.?*,how_ex}}

       Brace expansion introduces a slight
       incompatibility	 with	historical
       versions	 of sh.	 sh does not treat
       opening or closing braces specially
       when they appear as part of a word,
       and preserves them in  the  output.
       Bash removes braces from words as a
       consequence   of	 brace	expansion.
       For example, a word entered  to	sh
       as file{1,2} appears identically in
       the  output.  The same word is out‐
       put as file1 file2 after	 expansion
       by  bash.   If strict compatibility
       with sh is desired, start bash with
       the +B option or disable brace  ex‐
       pansion	with  the +B option to the
       set command (see SHELL BUILTIN COM‐
       MANDS below).

   Tilde Expansion
       If a word begins with  an  unquoted
       tilde  character	 (`~'), all of the
       characters preceding the first  un‐
       quoted slash (or all characters, if
       there  is  no  unquoted	slash) are
       considered a tilde-prefix.  If none
       of the characters in the tilde-pre‐
       fix are quoted, the  characters	in
       the   tilde-prefix   following  the
       tilde are treated as a possible lo‐
       gin name.  If this  login  name	is
       the  null  string, the tilde is re‐
       placed with the value of the  shell
       parameter  HOME.	 If HOME is unset,
       the home directory of the user exe‐
       cuting the shell is substituted in‐
       stead.  Otherwise, the tilde-prefix
       is replaced with the home directory
       associated with the specified login
       name.

       If the tilde-prefix is a `~+',  the
       value of the shell variable PWD re‐
       places  the  tilde-prefix.   If the
       tilde-prefix is a `~-',	the  value
       of the shell variable OLDPWD, if it
       is  set,	 is  substituted.   If the
       characters following the	 tilde	in
       the  tilde-prefix consist of a num‐
       ber N, optionally prefixed by a `+'
       or a `-', the tilde-prefix  is  re‐
       placed  with the corresponding ele‐
       ment from the directory	stack,	as
       it  would  be displayed by the dirs
       builtin invoked with the tilde-pre‐
       fix as an argument.  If the charac‐
       ters following  the  tilde  in  the
       tilde-prefix  consist  of  a number
       without a leading `+' or	 `-',  `+'
       is assumed.

       If  the	login  name is invalid, or
       the tilde expansion fails, the word
       is unchanged.

       Each variable assignment is checked
       for unquoted tilde-prefixes immedi‐
       ately following a : or the first =.
       In these cases, tilde expansion	is
       also  performed.	 Consequently, one
       may use filenames  with	tildes	in
       assignments  to PATH, MAILPATH, and
       CDPATH, and the shell  assigns  the
       expanded value.

       Bash  also performs tilde expansion
       on words satisfying the	conditions
       of  variable  assignments  (as  de‐
       scribed	above  under   PARAMETERS)
       when  they  appear  as arguments to
       simple commands.	 Bash does not	do
       this,  except  for  the declaration
       commands	 listed	 above,	 when	in
       posix mode.

   Parameter Expansion
       The  `$' character introduces para‐
       meter expansion, command	 substitu‐
       tion, or arithmetic expansion.  The
       parameter  name or symbol to be ex‐
       panded may be enclosed  in  braces,
       which  are  optional  but  serve to
       protect the variable to be expanded
       from characters immediately follow‐
       ing it which could  be  interpreted
       as part of the name.

       When  braces are used, the matching
       ending brace is the first  `}'  not
       escaped	by a backslash or within a
       quoted string, and  not	within	an
       embedded arithmetic expansion, com‐
       mand substitution, or parameter ex‐
       pansion.

       ${parameter}
	      The  value  of  parameter is
	      substituted.  The braces are
	      required when parameter is a
	      positional  parameter   with
	      more than one digit, or when
	      parameter	 is  followed by a
	      character which is not to be
	      interpreted as part  of  its
	      name.   The  parameter  is a
	      shell parameter as described
	      above PARAMETERS) or an  ar‐
	      ray reference (Arrays).

       If the first character of parameter
       is  an  exclamation  point (!), and
       parameter is not a nameref, it  in‐
       troduces	 a  level  of indirection.
       Bash uses the value formed  by  ex‐
       panding	the  rest  of parameter as
       the new parameter; this is then ex‐
       panded and that value  is  used	in
       the  rest  of the expansion, rather
       than the expansion of the  original
       parameter.   This is known as indi‐
       rect expansion.	The value is  sub‐
       ject  to tilde expansion, parameter
       expansion,  command   substitution,
       and arithmetic expansion.  If para‐
       meter is a nameref, this expands to
       the  name  of  the parameter refer‐
       enced by parameter instead of  per‐
       forming	the  complete indirect ex‐
       pansion.	 The  exceptions  to  this
       are  the	 expansions of ${!prefix*}
       and  ${!name[@]}	 described  below.
       The  exclamation point must immedi‐
       ately follow the left brace in  or‐
       der to introduce indirection.

       In each of the cases below, word is
       subject to tilde expansion, parame‐
       ter  expansion,	command	 substitu‐
       tion, and arithmetic expansion.

       When not performing  substring  ex‐
       pansion, using the forms documented
       below  (e.g., :-), bash tests for a
       parameter that is  unset	 or  null.
       Omitting	 the  colon  results  in a
       test only for a parameter  that	is
       unset.

       ${parameter:-word}
	      Use  Default Values.  If pa‐
	      rameter is  unset	 or  null,
	      the  expansion  of  word	is
	      substituted.  Otherwise, the
	      value of parameter  is  sub‐
	      stituted.
       ${parameter:=word}
	      Assign  Default  Values.	If
	      parameter is unset or  null,
	      the expansion of word is as‐
	      signed  to  parameter.   The
	      value of parameter  is  then
	      substituted.  Positional pa‐
	      rameters and special parame‐
	      ters  may not be assigned to
	      in this way.
       ${parameter:?word}
	      Display Error if Null or Un‐
	      set.  If parameter  is  null
	      or  unset,  the expansion of
	      word (or a message  to  that
	      effect   if   word   is  not
	      present) is written  to  the
	      standard	 error	 and   the
	      shell, if it is not interac‐
	      tive, exits.  Otherwise, the
	      value of parameter  is  sub‐
	      stituted.
       ${parameter:+word}
	      Use Alternate Value.  If pa‐
	      rameter  is  null	 or unset,
	      nothing is substituted, oth‐
	      erwise the expansion of word
	      is substituted.
       ${parameter:offset}
       ${parameter:offset:length}
	      Substring	 Expansion.    Ex‐
	      pands  to up to length char‐
	      acters of the value of para‐
	      meter starting at the  char‐
	      acter  specified	by offset.
	      If parameter is @ or  *,	an
	      indexed array subscripted by
	      @	 or  *,	 or an associative
	      array name, the results dif‐
	      fer as described below.	If
	      length  is  omitted, expands
	      to  the  substring  of   the
	      value  of parameter starting
	      at the  character	 specified
	      by  offset  and extending to
	      the  end	 of   the   value.
	      length and offset are arith‐
	      metic    expressions    (see
	      ARITHMETIC  EVALUATION   be‐
	      low).

	      If  offset  evaluates  to	 a
	      number less than	zero,  the
	      value  is	 used as an offset
	      in characters from  the  end
	      of  the  value of parameter.
	      If  length  evaluates  to	 a
	      number less than zero, it is
	      interpreted  as an offset in
	      characters from the  end	of
	      the   value   of	 parameter
	      rather  than  a  number	of
	      characters,  and	the expan‐
	      sion is the  characters  be‐
	      tween  offset  and  that re‐
	      sult.  Note that a  negative
	      offset   must  be	 separated
	      from the colon by	 at  least
	      one  space  to  avoid  being
	      confused with the :-  expan‐
	      sion.

	      If  parameter is @ or *, the
	      result is length	positional
	      parameters beginning at off‐
	      set.   A	negative offset is
	      taken   relative	 to    one
	      greater  than  the  greatest
	      positional parameter, so	an
	      offset  of  -1  evaluates to
	      the last positional  parame‐
	      ter.  It is an expansion er‐
	      ror if length evaluates to a
	      number less than zero.

	      If  parameter  is an indexed
	      array name subscripted by	 @
	      or  *,  the  result  is  the
	      length members of the  array
	      beginning	  with	 ${parame‐
	      ter[offset]}.   A	  negative
	      offset  is taken relative to
	      one greater than the maximum
	      index of the  specified  ar‐
	      ray.  It is an expansion er‐
	      ror if length evaluates to a
	      number less than zero.

	      Substring	 expansion applied
	      to an associative array pro‐
	      duces undefined results.

	      Substring indexing is  zero-
	      based  unless the positional
	      parameters  are	used,	in
	      which   case   the  indexing
	      starts at 1 by default.	If
	      offset  is  0, and the posi‐
	      tional parameters are  used,
	      $0 is prefixed to the list.

       ${!prefix*}
       ${!prefix@}
	      Names  matching prefix.  Ex‐
	      pands to the names of  vari‐
	      ables whose names begin with
	      prefix,	separated  by  the
	      first character of  the  IFS
	      special variable.	 When @ is
	      used  and	 the expansion ap‐
	      pears within double  quotes,
	      each  variable  name expands
	      to a separate word.

       ${!name[@]}
       ${!name[*]}
	      List of array keys.  If name
	      is an  array  variable,  ex‐
	      pands  to	 the list of array
	      indices (keys)  assigned	in
	      name.  If name is not an ar‐
	      ray, expands to 0 if name is
	      set   and	  null	otherwise.
	      When @ is used and  the  ex‐
	      pansion  appears within dou‐
	      ble quotes, each key expands
	      to a separate word.

       ${#parameter}
	      Parameter	   length.     The
	      length  in characters of the
	      value of parameter  is  sub‐
	      stituted.	 If parameter is *
	      or  @, the value substituted
	      is the number of	positional
	      parameters.  If parameter is
	      an array name subscripted by
	      *	 or  @,	 the value substi‐
	      tuted is the number of  ele‐
	      ments  in the array.  If pa‐
	      rameter is an indexed  array
	      name  subscripted by a nega‐
	      tive number, that number	is
	      interpreted  as  relative to
	      one greater than the maximum
	      index of parameter, so nega‐
	      tive indices count back from
	      the end of the array, and an
	      index of -1  references  the
	      last element.

       ${parameter#word}
       ${parameter##word}
	      Remove  matching prefix pat‐
	      tern.  The word is  expanded
	      to produce a pattern just as
	      in  pathname  expansion, and
	      matched against the expanded
	      value of parameter using the
	      rules described  under  Pat‐
	      tern Matching below.  If the
	      pattern  matches	the begin‐
	      ning of the value of parame‐
	      ter, then the result of  the
	      expansion	 is  the  expanded
	      value of parameter with  the
	      shortest	 matching  pattern
	      (the  ``#''  case)  or   the
	      longest	matching   pattern
	      (the ``##''  case)  deleted.
	      If  parameter is @ or *, the
	      pattern removal operation is
	      applied to  each	positional
	      parameter	 in  turn, and the
	      expansion is  the	 resultant
	      list.   If  parameter  is an
	      array  variable  subscripted
	      with @ or *, the pattern re‐
	      moval  operation	is applied
	      to each member of the  array
	      in  turn,	 and the expansion
	      is the resultant list.

       ${parameter%word}
       ${parameter%%word}
	      Remove matching suffix  pat‐
	      tern.   The word is expanded
	      to produce a pattern just as
	      in pathname  expansion,  and
	      matched against the expanded
	      value of parameter using the
	      rules  described	under Pat‐
	      tern Matching below.  If the
	      pattern matches  a  trailing
	      portion	of   the  expanded
	      value of parameter, then the
	      result of the  expansion	is
	      the  expanded value of para‐
	      meter  with   the	  shortest
	      matching	pattern (the ``%''
	      case) or the longest  match‐
	      ing   pattern   (the  ``%%''
	      case) deleted.  If parameter
	      is @ or *, the  pattern  re‐
	      moval  operation	is applied
	      to each positional parameter
	      in turn, and  the	 expansion
	      is  the  resultant list.	If
	      parameter is an array  vari‐
	      able  subscripted	 with @ or
	      *, the pattern removal oper‐
	      ation  is	 applied  to  each
	      member of the array in turn,
	      and the expansion is the re‐
	      sultant list.

       ${parameter/pattern/string}
       ${parameter//pattern/string}
       ${parameter/#pattern/string}
       ${parameter/%pattern/string}
	      Pattern  substitution.   The
	      pattern is expanded to  pro‐
	      duce  a  pattern	just as in
	      pathname expansion.  Parame‐
	      ter  is  expanded	 and   the
	      longest	match  of  pattern
	      against  its  value  is  re‐
	      placed  with string.  string
	      undergoes	 tilde	expansion,
	      parameter	 and  variable ex‐
	      pansion,	arithmetic  expan‐
	      sion,  command  and  process
	      substitution, and quote  re‐
	      moval.   The  match  is per‐
	      formed using the	rules  de‐
	      scribed under Pattern Match‐
	      ing  below.   In	the  first
	      form above, only	the  first
	      match is replaced.  If there
	      are  two	slashes separating
	      parameter and  pattern  (the
	      second   form   above),  all
	      matches of pattern  are  re‐
	      placed with string.  If pat‐
	      tern  is	preceded by # (the
	      third form above),  it  must
	      match  at	 the  beginning of
	      the expanded value of  para‐
	      meter.   If  pattern is pre‐
	      ceded by % (the fourth  form
	      above), it must match at the
	      end of the expanded value of
	      parameter.  If the expansion
	      of  string  is null, matches
	      of pattern are deleted.	If
	      string  is  null, matches of
	      pattern are deleted and  the
	      /	 following  pattern may be
	      omitted.

	      If  the	patsub_replacement
	      shell  option is enabled us‐
	      ing shopt, any unquoted  in‐
	      stances  of  & in string are
	      replaced with  the  matching
	      portion of pattern.

	      Quoting  any  part of string
	      inhibits replacement in  the
	      expansion of the quoted por‐
	      tion,  including replacement
	      strings  stored	in   shell
	      variables.   Backslash  will
	      escape  &	 in  string;   the
	      backslash	 is removed in or‐
	      der to permit a literal & in
	      the   replacement	   string.
	      Backslash	 can  also be used
	      to escape	 a  backslash;	\\
	      results  in  a literal back‐
	      slash  in	 the  replacement.
	      Users  should  take  care if
	      string is	 double-quoted	to
	      avoid  unwanted interactions
	      between  the  backslash  and
	      double-quoting,  since back‐
	      slash  has  special  meaning
	      within  double quotes.  Pat‐
	      tern  substitution  performs
	      the check for unquoted & af‐
	      ter  expanding string; shell
	      programmers should quote any
	      occurrences of &	they  want
	      to be taken literally in the
	      replacement  and	ensure any
	      instances of & they want	to
	      be replaced are unquoted.

	      If the nocasematch shell op‐
	      tion  is	enabled, the match
	      is performed without  regard
	      to  the  case  of alphabetic
	      characters.  If parameter is
	      @ or *, the substitution op‐
	      eration is applied  to  each
	      positional    parameter	in
	      turn, and the  expansion	is
	      the  resultant list.  If pa‐
	      rameter is an array variable
	      subscripted with @ or *, the
	      substitution  operation	is
	      applied  to  each	 member of
	      the array in turn,  and  the
	      expansion	 is  the resultant
	      list.

       ${parameter^pattern}
       ${parameter^^pattern}
       ${parameter,pattern}
       ${parameter,,pattern}
	      Case modification.  This ex‐
	      pansion modifies the case of
	      alphabetic characters in pa‐
	      rameter.	The pattern is ex‐
	      panded to produce a  pattern
	      just  as	in pathname expan‐
	      sion.  Each character in the
	      expanded value of	 parameter
	      is  tested  against pattern,
	      and, if it matches the  pat‐
	      tern, its case is converted.
	      The  pattern  should not at‐
	      tempt to match more than one
	      character.  The  ^  operator
	      converts	lowercase  letters
	      matching pattern	to  upper‐
	      case;  the  ,  operator con‐
	      verts   matching	 uppercase
	      letters  to  lowercase.  The
	      ^^ and ,, expansions convert
	      each  matched  character	in
	      the  expanded  value;  the ^
	      and , expansions	match  and
	      convert only the first char‐
	      acter in the expanded value.
	      If pattern is omitted, it is
	      treated	like  a	 ?,  which
	      matches every character.	If
	      parameter is  @  or  *,  the
	      case  modification operation
	      is  applied  to  each  posi‐
	      tional  parameter	 in  turn,
	      and the expansion is the re‐
	      sultant list.  If	 parameter
	      is  an  array  variable sub‐
	      scripted with @  or  *,  the
	      case  modification operation
	      is applied to each member of
	      the array in turn,  and  the
	      expansion	 is  the resultant
	      list.

       ${parameter@operator}
	      Parameter	   transformation.
	      The  expansion  is  either a
	      transformation of the  value
	      of  parameter or information
	      about parameter itself,  de‐
	      pending  on the value of op‐
	      erator.  Each operator is	 a
	      single letter:

	      U	     The  expansion  is	 a
		     string  that  is  the
		     value   of	 parameter
		     with lowercase alpha‐
		     betic characters con‐
		     verted to uppercase.
	      u	     The  expansion  is	 a
		     string  that  is  the
		     value  of	 parameter
		     with  the first char‐
		     acter  converted	to
		     uppercase,	 if  it is
		     alphabetic.
	      L	     The  expansion  is	 a
		     string  that  is  the
		     value  of	 parameter
		     with uppercase alpha‐
		     betic characters con‐
		     verted to lowercase.
	      Q	     The  expansion  is	 a
		     string  that  is  the
		     value   of	 parameter
		     quoted  in	 a  format
		     that can be reused as
		     input.
	      E	     The  expansion  is	 a
		     string  that  is  the
		     value   of	 parameter
		     with backslash escape
		     sequences expanded as
		     with the $'...' quot‐
		     ing mechanism.
	      P	     The  expansion  is	 a
		     string  that  is  the
		     result  of	 expanding
		     the  value of parame‐
		     ter as if it  were	 a
		     prompt   string  (see
		     PROMPTING below).
	      A	     The  expansion  is	 a
		     string in the form of
		     an	 assignment state‐
		     ment or declare  com‐
		     mand  that, if evalu‐
		     ated,  will  recreate
		     parameter	 with  its
		     attributes and value.
	      K	     Produces a	 possibly-
		     quoted version of the
		     value  of	parameter,
		     except that it prints
		     the values of indexed
		     and  associative  ar‐
		     rays as a sequence of
		     quoted	 key-value
		     pairs   (see   Arrays
		     above).
	      a	     The  expansion  is	 a
		     string consisting	of
		     flag   values  repre‐
		     senting   parameter's
		     attributes.
	      k	     Like  the K transfor‐
		     mation,  but  expands
		     the  keys	and values
		     of indexed and  asso‐
		     ciative   arrays	to
		     separate words  after
		     word splitting.

	      If  parameter is @ or *, the
	      operation is applied to each
	      positional   parameter	in
	      turn,  and  the expansion is
	      the resultant list.  If  pa‐
	      rameter is an array variable
	      subscripted with @ or *, the
	      operation is applied to each
	      member of the array in turn,
	      and the expansion is the re‐
	      sultant list.

	      The  result of the expansion
	      is subject to word splitting
	      and  pathname  expansion	as
	      described below.

   Command Substitution
       Command	 substitution  allows  the
       output of a command to replace  the
       command name.  There are two forms:

	      $(command)
       or
	      `command`

       Bash performs the expansion by exe‐
       cuting  command in a subshell envi‐
       ronment and replacing  the  command
       substitution with the standard out‐
       put of the command, with any trail‐
       ing   newlines  deleted.	  Embedded
       newlines are not deleted, but  they
       may  be	removed during word split‐
       ting.   The  command   substitution
       $(cat  file) can be replaced by the
       equivalent but faster $(< file).

       When the old-style  backquote  form
       of  substitution is used, backslash
       retains its literal meaning  except
       when  followed  by $, `, or \.  The
       first backquote not preceded  by	 a
       backslash  terminates  the  command
       substitution.	When   using   the
       $(command) form, all characters be‐
       tween  the  parentheses make up the
       command;	 none  are  treated   spe‐
       cially.

       Command	  substitutions	  may	be
       nested.	To  nest  when	using  the
       backquoted  form,  escape the inner
       backquotes with backslashes.

       If the substitution appears  within
       double  quotes,	word splitting and
       pathname	 expansion  are	 not  per‐
       formed on the results.

   Arithmetic Expansion
       Arithmetic   expansion  allows  the
       evaluation of an arithmetic expres‐
       sion and the  substitution  of  the
       result.	 The format for arithmetic
       expansion is:

	      $((expression))

       The  old	 format	 $[expression]	is
       deprecated  and	will be removed in
       upcoming versions of bash.

       The expression undergoes	 the  same
       expansions  as  if  it  were within
       double  quotes,	but  double  quote
       characters  in  expression  are not
       treated specially and are  removed.
       All  tokens  in	the expression un‐
       dergo parameter and variable expan‐
       sion,  command  substitution,   and
       quote   removal.	   The	result	is
       treated as the  arithmetic  expres‐
       sion  to	 be evaluated.	Arithmetic
       expansions may be nested.

       The evaluation is performed accord‐
       ing to the rules listed below under
       ARITHMETIC EVALUATION.  If  expres‐
       sion is invalid, bash prints a mes‐
       sage indicating failure and no sub‐
       stitution occurs.

   Process Substitution
       Process	 substitution	allows	 a
       process's input or output to be re‐
       ferred to  using	 a  filename.	It
       takes   the   form  of  <(list)	or
       >(list).	 The process list  is  run
       asynchronously,	and  its  input or
       output appears as a filename.  This
       filename is passed as  an  argument
       to  the	current command as the re‐
       sult  of	 the  expansion.   If  the
       >(list)	form  is  used, writing to
       the file	 will  provide	input  for
       list.  If the <(list) form is used,
       the  file  passed  as  an  argument
       should be read to obtain the output
       of list.	 Process  substitution	is
       supported  on  systems that support
       named pipes (FIFOs) or the  /dev/fd
       method of naming open files.

       When  available,	 process substitu‐
       tion  is	 performed  simultaneously
       with  parameter and variable expan‐
       sion,  command  substitution,   and
       arithmetic expansion.

   Word Splitting
       The  shell scans the results of pa‐
       rameter expansion, command  substi‐
       tution,	and  arithmetic	 expansion
       that did not  occur  within  double
       quotes for word splitting.

       The  shell treats each character of
       IFS as a delimiter, and splits  the
       results	of  the	 other	expansions
       into words using	 these	characters
       as  field  terminators.	 If IFS is
       unset,  or  its	value  is  exactly
       <space><tab><newline>, the default,
       then  sequences	of <space>, <tab>,
       and <newline> at the beginning  and
       end  of the results of the previous
       expansions are ignored, and any se‐
       quence of IFS characters not at the
       beginning or end serves to  delimit
       words.	If  IFS	 has a value other
       than the default, then sequences of
       the  whitespace	characters  space,
       tab, and newline are ignored at the
       beginning  and  end of the word, as
       long as the whitespace character is
       in the value of IFS (an IFS  white‐
       space character).  Any character in
       IFS  that  is  not  IFS whitespace,
       along with any adjacent IFS  white‐
       space characters, delimits a field.
       A  sequence of IFS whitespace char‐
       acters is also treated as a  delim‐
       iter.  If the value of IFS is null,
       no word splitting occurs.

       Explicit	 null arguments ("" or '')
       are retained and passed to commands
       as  empty  strings.   Unquoted  im‐
       plicit  null  arguments,	 resulting
       from the	 expansion  of	parameters
       that  have  no values, are removed.
       If a parameter with no value is ex‐
       panded within double quotes, a null
       argument results	 and  is  retained
       and passed to a command as an empty
       string.	 When  a quoted null argu‐
       ment appears  as	 part  of  a  word
       whose  expansion	 is  non-null, the
       null argument is removed.  That is,
       the word -d'' becomes -d after word
       splitting  and  null  argument  re‐
       moval.

       Note  that  if no expansion occurs,
       no splitting is performed.

   Pathname Expansion
       After word splitting, unless the -f
       option has  been	 set,  bash  scans
       each  word for the characters *, ?,
       and [.  If one of these	characters
       appears,	 and  is  not quoted, then
       the word is regarded as a  pattern,
       and replaced with an alphabetically
       sorted  list  of filenames matching
       the pattern (see	 Pattern  Matching
       below).	 If  no matching filenames
       are found,  and	the  shell  option
       nullglob	 is  not enabled, the word
       is left unchanged.  If the nullglob
       option is set, and no  matches  are
       found, the word is removed.  If the
       failglob	 shell	option is set, and
       no matches are found, an error mes‐
       sage is printed and the command	is
       not  executed.  If the shell option
       nocaseglob is enabled, the match is
       performed  without  regard  to  the
       case   of   alphabetic  characters.
       Note that when using range  expres‐
       sions  like [a-z] (see below), let‐
       ters of the other case may  be  in‐
       cluded, depending on the setting of
       LC_COLLATE.  When a pattern is used
       for pathname expansion, the charac‐
       ter  ``.''   at the start of a name
       or immediately  following  a  slash
       must  be matched explicitly, unless
       the shell option	 dotglob  is  set.
       In  order  to  match  the filenames
       ``.''  and ``..'', the pattern must
       begin  with  ``.''  (for	  example,
       ``.?''),	 even  if  dotglob is set.
       If the globskipdots shell option is
       enabled, the filenames  ``.''   and
       ``..''	are never matched, even if
       the pattern begins  with	 a  ``.''.
       When  not  matching  pathnames, the
       ``.''   character  is  not  treated
       specially.   When  matching a path‐
       name, the slash character must  al‐
       ways  be	 matched  explicitly  by a
       slash in the pattern, but in  other
       matching contexts it can be matched
       by  a  special pattern character as
       described   below   under   Pattern
       Matching.   See	the description of
       shopt  below  under  SHELL  BUILTIN
       COMMANDS	 for  a description of the
       nocaseglob, nullglob, globskipdots,
       failglob,  and  dotglob	shell  op‐
       tions.

       The  GLOBIGNORE	shell variable may
       be used to restrict the set of file
       names matching a pattern.  If  GLO‐
       BIGNORE	is set, each matching file
       name that also matches one  of  the
       patterns	 in  GLOBIGNORE is removed
       from the list of matches.   If  the
       nocaseglob   option   is	 set,  the
       matching against	 the  patterns	in
       GLOBIGNORE is performed without re‐
       gard  to case.  The filenames ``.''
       and ``..''  are always ignored when
       GLOBIGNORE is  set  and	not  null.
       However,	 setting  GLOBIGNORE  to a
       non-null value has  the	effect	of
       enabling	 the dotglob shell option,
       so all  other  filenames	 beginning
       with  a	``.''  will match.  To get
       the old behavior of ignoring  file‐
       names  beginning with a ``.'', make
       ``.*''  one of the patterns in GLO‐
       BIGNORE.	  The  dotglob	option	is
       disabled	 when GLOBIGNORE is unset.
       The  pattern  matching  honors  the
       setting	of  the	 extglob shell op‐
       tion.

       Pattern Matching

       Any character  that  appears  in	 a
       pattern,	 other	than  the  special
       pattern characters described below,
       matches itself.	The NUL	 character
       may  not	 occur	in  a  pattern.	 A
       backslash  escapes  the	 following
       character;  the	escaping backslash
       is discarded  when  matching.   The
       special	pattern characters must be
       quoted if they are  to  be  matched
       literally.

       The special pattern characters have
       the following meanings:

	      *	     Matches  any  string,
		     including	the   null
		     string.	When   the
		     globstar shell option
		     is enabled, and *	is
		     used  in  a  pathname
		     expansion	  context,
		     two  adjacent *s used
		     as a  single  pattern
		     will  match all files
		     and zero or more  di‐
		     rectories	and subdi‐
		     rectories.	  If  fol‐
		     lowed by a /, two ad‐
		     jacent  *s will match
		     only directories  and
		     subdirectories.
	      ?	     Matches   any  single
		     character.
	      [...]  Matches  any  one	of
		     the  enclosed charac‐
		     ters.   A	 pair	of
		     characters	 separated
		     by a hyphen denotes a
		     range expression; any
		     character that  falls
		     between   those   two
		     characters,    inclu‐
		     sive,  using the cur‐
		     rent locale's collat‐
		     ing   sequence    and
		     character	 set,	is
		     matched.	 If    the
		     first  character fol‐
		     lowing the [ is  a	 !
		     or a ^ then any char‐
		     acter not enclosed is
		     matched.  The sorting
		     order  of	characters
		     in range expressions,
		     and  the	characters
		     included	 in    the
		     range, are determined
		     by the current locale
		     and the values of the
		     LC_COLLATE or  LC_ALL
		     shell  variables,	if
		     set.  To  obtain  the
		     traditional interpre‐
		     tation  of	 range ex‐
		     pressions,	     where
		     [a-d]  is	equivalent
		     to [abcd], set  value
		     of	 the  LC_ALL shell
		     variable to C, or en‐
		     able  the	 globasci‐
		     iranges shell option.
		     A - may be matched by
		     including	it  as the
		     first or last charac‐
		     ter in the set.  A	 ]
		     may be matched by in‐
		     cluding   it  as  the
		     first  character	in
		     the set.

		     Within [ and ], char‐
		     acter  classes can be
		     specified	using  the
		     syntax	[:class:],
		     where class is one of
		     the following classes
		     defined in the  POSIX
		     standard:
		     alnum   alpha   ascii
		     blank   cntrl   digit
		     graph   lower   print
		     punct   space   upper
		     word xdigit
		     A	 character   class
		     matches any character
		     belonging	 to   that
		     class.	The   word
		     character	     class
		     matches letters, dig‐
		     its,  and the charac‐
		     ter _.

		     Within [  and  ],	an
		     equivalence class can
		     be	  specified  using
		     the   syntax   [=c=],
		     which   matches   all
		     characters	 with  the
		     same collation weight
		     (as  defined  by  the
		     current  locale)	as
		     the character c.

		     Within  [	and ], the
		     syntax	[.symbol.]
		     matches the collating
		     symbol symbol.

       If  the extglob shell option is en‐
       abled using the shopt builtin,  the
       shell  recognizes  several extended
       pattern matching operators.  In the
       following description,  a  pattern-
       list  is a list of one or more pat‐
       terns separated by a |.	 Composite
       patterns may be formed using one or
       more of the following sub-patterns:

	      ?(pattern-list)
		     Matches  zero  or one
		     occurrence	  of   the
		     given patterns
	      *(pattern-list)
		     Matches  zero or more
		     occurrences  of   the
		     given patterns
	      +(pattern-list)
		     Matches  one  or more
		     occurrences  of   the
		     given patterns
	      @(pattern-list)
		     Matches  one  of  the
		     given patterns
	      !(pattern-list)
		     Matches anything  ex‐
		     cept one of the given
		     patterns

       Theextglob  option  changes the be‐
       havior of  the  parser,	since  the
       parentheses are normally treated as
       operators  with	syntactic meaning.
       To ensure  that	extended  matching
       patterns are parsed correctly, make
       sure that extglob is enabled before
       parsing	constructs  containing the
       patterns, including shell functions
       and command substitutions.

       When matching filenames,	 the  dot‐
       glob  shell  option  determines the
       set of filenames that  are  tested:
       when dotglob is enabled, the set of
       filenames includes all files begin‐
       ning  with  ``.'',  but	``.''  and
       ``..'' must be matched by a pattern
       or sub-pattern that begins  with	 a
       dot;  when  it is disabled, the set
       does not include any filenames  be‐
       ginning	with ``.'' unless the pat‐
       tern or sub-pattern begins  with	 a
       ``.''.	As above, ``.'' only has a
       special meaning when matching file‐
       names.

       Complicated extended pattern match‐
       ing against long strings	 is  slow,
       especially  when	 the patterns con‐
       tain alternations and  the  strings
       contain	multiple  matches.   Using
       separate	 matches  against  shorter
       strings, or using arrays of strings
       instead	of  a  single long string,
       may be faster.

   Quote Removal
       After the preceding expansions, all
       unquoted occurrences of the charac‐
       ters \, ', and " that did  not  re‐
       sult  from  one of the above expan‐
       sions are removed.

REDIRECTION
       Before a command is  executed,  its
       input  and output may be redirected
       using  a	 special  notation  inter‐
       preted  by  the shell.  Redirection
       allows commands' file handles to be
       duplicated, opened, closed, made to
       refer to different files,  and  can
       change  the files the command reads
       from and	 writes	 to.   Redirection
       may  also  be  used  to modify file
       handles in the current shell execu‐
       tion  environment.   The	 following
       redirection  operators  may precede
       or appear anywhere within a  simple
       command	or  may	 follow a command.
       Redirections are processed  in  the
       order  they  appear,  from  left to
       right.

       Each redirection that may  be  pre‐
       ceded  by  a file descriptor number
       may instead be preceded by  a  word
       of  the	form  {varname}.   In this
       case, for each redirection operator
       except >&- and <&-, the shell  will
       allocate	 a file descriptor greater
       than or equal to 10 and	assign	it
       to  varname.  If >&- or <&- is pre‐
       ceded by {varname},  the	 value	of
       varname defines the file descriptor
       to  close.   If	{varname}  is sup‐
       plied, the redirection persists be‐
       yond the scope of the command,  al‐
       lowing the shell programmer to man‐
       age  the file descriptor's lifetime
       manually.  The varredir_close shell
       option manages this behavior.

       In the following	 descriptions,	if
       the file descriptor number is omit‐
       ted, and the first character of the
       redirection   operator  is  <,  the
       redirection refers to the  standard
       input  (file descriptor 0).  If the
       first character of the  redirection
       operator	  is  >,  the  redirection
       refers to the standard output (file
       descriptor 1).

       The word following the  redirection
       operator	 in the following descrip‐
       tions, unless otherwise	noted,	is
       subjected to brace expansion, tilde
       expansion,  parameter  and variable
       expansion,  command   substitution,
       arithmetic   expansion,	quote  re‐
       moval, pathname expansion, and word
       splitting.  If it expands  to  more
       than  one word, bash reports an er‐
       ror.

       Note that the order of redirections
       is significant.	For  example,  the
       command

	      ls > dirlist 2>&1

       directs	both  standard	output and
       standard error to the file dirlist,
       while the command

	      ls 2>&1 > dirlist

       directs only the standard output to
       file dirlist, because the  standard
       error was duplicated from the stan‐
       dard  output  before  the  standard
       output was redirected to dirlist.

       Bash handles several filenames spe‐
       cially when they are used in  redi‐
       rections,  as described in the fol‐
       lowing  table.	If  the	 operating
       system  on  which  bash	is running
       provides these special files,  bash
       will  use  them;	 otherwise it will
       emulate them  internally	 with  the
       behavior described below.

	      /dev/fd/fd
		     If	 fd is a valid in‐
		     teger, file  descrip‐
		     tor fd is duplicated.
	      /dev/stdin
		     File  descriptor 0 is
		     duplicated.
	      /dev/stdout
		     File descriptor 1	is
		     duplicated.
	      /dev/stderr
		     File  descriptor 2 is
		     duplicated.
	      /dev/tcp/host/port
		     If host  is  a  valid
		     hostname  or Internet
		     address, and port	is
		     an	 integer port num‐
		     ber or service  name,
		     bash attempts to open
		     the corresponding TCP
		     socket.
	      /dev/udp/host/port
		     If	 host  is  a valid
		     hostname or  Internet
		     address,  and port is
		     an integer port  num‐
		     ber  or service name,
		     bash attempts to open
		     the corresponding UDP
		     socket.

       A failure to open or create a  file
       causes the redirection to fail.

       Redirections using file descriptors
       greater	than 9 should be used with
       care, as	 they  may  conflict  with
       file descriptors the shell uses in‐
       ternally.

       Note  that the exec builtin command
       can make redirections  take  effect
       in the current shell.

   Redirecting Input
       Redirection  of	input  causes  the
       file whose name	results	 from  the
       expansion  of word to be opened for
       reading on file	descriptor  n,	or
       the standard input (file descriptor
       0) if n is not specified.

       The  general format for redirecting
       input is:

	      [n]<word

   Redirecting Output
       Redirection of  output  causes  the
       file  whose  name  results from the
       expansion of word to be opened  for
       writing	on  file  descriptor n, or
       the standard output (file  descrip‐
       tor  1)	if n is not specified.	If
       the file does not exist it is  cre‐
       ated;  if it does exist it is trun‐
       cated to zero size.

       The general format for  redirecting
       output is:

	      [n]>word

       If  the	redirection operator is >,
       and the noclobber option to the set
       builtin has been enabled, the redi‐
       rection will fail if the file whose
       name results from the expansion	of
       word  exists and is a regular file.
       If the redirection operator is  >|,
       or  the	redirection  operator is >
       and the noclobber option to the set
       builtin command is not enabled, the
       redirection is  attempted  even	if
       the file named by word exists.

   Appending Redirected Output
       Redirection of output in this fash‐
       ion  causes the file whose name re‐
       sults from the expansion of word to
       be opened for appending on file de‐
       scriptor n, or the standard  output
       (file  descriptor  1)  if  n is not
       specified.  If the  file	 does  not
       exist it is created.

       The  general  format  for appending
       output is:

	      [n]>>word

   Redirecting Standard Output	and  Stan‐
       dard Error
       This   construct	 allows	 both  the
       standard output (file descriptor 1)
       and the standard error output (file
       descriptor 2) to be  redirected	to
       the  file  whose name is the expan‐
       sion of word.

       There are two formats for redirect‐
       ing standard  output  and  standard
       error:

	      &>word
       and
	      >&word

       Of the two forms, the first is pre‐
       ferred.	  This	 is   semantically
       equivalent to

	      >word 2>&1

       When using the  second  form,  word
       may  not	 expand	 to a number or -.
       If it does, other redirection oper‐
       ators apply (see	 Duplicating  File
       Descriptors  below) for compatibil‐
       ity reasons.

   Appending Standard Output and  Standard
       Error
       This   construct	 allows	 both  the
       standard output (file descriptor 1)
       and the standard error output (file
       descriptor 2) to be appended to the
       file whose name is the expansion of
       word.

       The format for  appending  standard
       output and standard error is:

	      &>>word

       This is semantically equivalent to

	      >>word 2>&1

       (see  Duplicating  File Descriptors
       below).

   Here Documents
       This type of redirection	 instructs
       the  shell  to  read input from the
       current source until  a	line  con‐
       taining	only  delimiter	 (with	no
       trailing blanks) is seen.   All	of
       the lines read up to that point are
       then used as the standard input (or
       file  descriptor	 n  if n is speci‐
       fied) for a command.

       The format of here-documents is:

	      [n]<<[-]word
		      here-document
	      delimiter

       No parameter  and  variable  expan‐
       sion,  command substitution, arith‐
       metic expansion, or pathname expan‐
       sion is performed on word.  If  any
       part  of word is quoted, the delim‐
       iter is the result of quote removal
       on word, and the lines in the here-
       document are not expanded.  If word
       is unquoted, all lines of the here-
       document are subjected to parameter
       expansion,  command   substitution,
       and arithmetic expansion, the char‐
       acter  sequence	\<newline>  is ig‐
       nored, and \ must be used to  quote
       the characters \, $, and `.

       If the redirection operator is <<-,
       then all leading tab characters are
       stripped	 from  input lines and the
       line  containing	 delimiter.   This
       allows  here-documents within shell
       scripts to be indented in a natural
       fashion.

   Here Strings
       A variant of  here  documents,  the
       format is:

	      [n]<<<word

       The word undergoes tilde expansion,
       parameter  and  variable expansion,
       command	substitution,	arithmetic
       expansion,   and	  quote	  removal.
       Pathname expansion and word  split‐
       ting are not performed.	The result
       is  supplied  as	 a  single string,
       with a  newline	appended,  to  the
       command	on  its standard input (or
       file descriptor n if  n	is  speci‐
       fied).

   Duplicating File Descriptors
       The redirection operator

	      [n]<&word

       is used to duplicate input file de‐
       scriptors.   If word expands to one
       or more digits, the file descriptor
       denoted by n is made to be  a  copy
       of  that	 file  descriptor.  If the
       digits in word  do  not	specify	 a
       file  descriptor	 open for input, a
       redirection error occurs.  If  word
       evaluates  to  -, file descriptor n
       is closed.  If n is not	specified,
       the standard input (file descriptor
       0) is used.

       The operator

	      [n]>&word

       is used similarly to duplicate out‐
       put  file descriptors.  If n is not
       specified,  the	 standard   output
       (file  descriptor  1)  is used.	If
       the digits in word do not specify a
       file descriptor open for output,	 a
       redirection  error occurs.  If word
       evaluates to -, file  descriptor	 n
       is closed.  As a special case, if n
       is  omitted,  and word does not ex‐
       pand to one or more  digits  or	-,
       the  standard  output  and standard
       error are redirected  as	 described
       previously.

   Moving File Descriptors
       The redirection operator

	      [n]<&digit-

       moves  the file descriptor digit to
       file descriptor n, or the  standard
       input  (file  descriptor 0) if n is
       not specified.  digit is closed af‐
       ter being duplicated to n.

       Similarly, the redirection operator

	      [n]>&digit-

       moves the file descriptor digit	to
       file  descriptor n, or the standard
       output (file descriptor 1) if n	is
       not specified.

   Opening  File  Descriptors  for Reading
       and Writing
       The redirection operator

	      [n]<>word

       causes the file whose name  is  the
       expansion  of word to be opened for
       both reading and	 writing  on  file
       descriptor n, or on file descriptor
       0  if  n	 is not specified.  If the
       file does not exist, it is created.

ALIASES
       Aliases allow a string to  be  sub‐
       stituted for a word when it is used
       as  the first word of a simple com‐
       mand.  The shell maintains  a  list
       of  aliases that may be set and un‐
       set  with  the  alias  and  unalias
       builtin commands (see SHELL BUILTIN
       COMMANDS below).	 The first word of
       each  simple  command, if unquoted,
       is checked to  see  if  it  has	an
       alias.	If  so,	 that  word is re‐
       placed by the text  of  the  alias.
       The  characters	/, $, `, and = and
       any of the shell metacharacters	or
       quoting characters listed above may
       not  appear  in an alias name.  The
       replacement text	 may  contain  any
       valid  shell input, including shell
       metacharacters.	The first word	of
       the  replacement text is tested for
       aliases, but a word that is identi‐
       cal to an alias being  expanded	is
       not  expanded  a second time.  This
       means that one may alias ls  to	ls
       -F, for instance, and bash does not
       try  to	recursively expand the re‐
       placement text.	If the last  char‐
       acter  of  the  alias  value  is	 a
       blank, then the next  command  word
       following the alias is also checked
       for alias expansion.

       Aliases are created and listed with
       the alias command, and removed with
       the unalias command.

       There is no mechanism for using ar‐
       guments	in  the	 replacement text.
       If  arguments  are  needed,  use	 a
       shell  function	(see FUNCTIONS be‐
       low).

       Aliases are not expanded	 when  the
       shell  is  not  interactive, unless
       the expand_aliases shell option	is
       set  using  shopt (see the descrip‐
       tion of shopt under  SHELL  BUILTIN
       COMMANDS below).

       The rules concerning the definition
       and  use	 of  aliases  are somewhat
       confusing.  Bash	 always	 reads	at
       least  one  complete line of input,
       and all lines that make up  a  com‐
       pound command, before executing any
       of the commands on that line or the
       compound	 command.  Aliases are ex‐
       panded when a command is read,  not
       when it is executed.  Therefore, an
       alias  definition  appearing on the
       same line as another  command  does
       not take effect until the next line
       of  input  is  read.   The commands
       following the alias  definition	on
       that  line  are not affected by the
       new alias.  This behavior  is  also
       an  issue  when	functions are exe‐
       cuted.  Aliases are expanded when a
       function definition  is	read,  not
       when  the function is executed, be‐
       cause a function definition is  it‐
       self  a command.	 As a consequence,
       aliases defined in a  function  are
       not   available	until  after  that
       function is executed.  To be  safe,
       always  put  alias definitions on a
       separate line, and do not use alias
       in compound commands.

       For almost every	 purpose,  aliases
       are superseded by shell functions.

FUNCTIONS
       A  shell	 function,  defined as de‐
       scribed above under SHELL  GRAMMAR,
       stores  a  series  of  commands for
       later execution.	 When the name	of
       a  shell function is used as a sim‐
       ple command name, the list of  com‐
       mands associated with that function
       name  is	 executed.   Functions are
       executed in the context of the cur‐
       rent shell; no new process is  cre‐
       ated  to	 interpret  them (contrast
       this with the execution of a  shell
       script).	  When	a function is exe‐
       cuted, the arguments to	the  func‐
       tion  become the positional parame‐
       ters  during  its  execution.   The
       special	parameter  # is updated to
       reflect the change.  Special  para‐
       meter  0	 is  unchanged.	 The first
       element of the FUNCNAME variable is
       set to the  name	 of  the  function
       while the function is executing.

       All other aspects of the shell exe‐
       cution  environment  are	 identical
       between a function and  its  caller
       with  these  exceptions:	 the DEBUG
       and RETURN traps (see the  descrip‐
       tion  of	 the  trap  builtin  under
       SHELL BUILTIN COMMANDS  below)  are
       not  inherited  unless the function
       has been given the trace	 attribute
       (see the description of the declare
       builtin	below) or the -o functrace
       shell option has been enabled  with
       the  set builtin (in which case all
       functions inherit the DEBUG and RE‐
       TURN traps), and the  ERR  trap	is
       not  inherited  unless  the  -o er‐
       rtrace shell option  has	 been  en‐
       abled.

       Variables local to the function may
       be  declared with the local builtin
       command (local  variables).   Ordi‐
       narily,	variables and their values
       are shared between the function and
       its caller.  If a variable  is  de‐
       clared  local, the variable's visi‐
       ble scope  is  restricted  to  that
       function	 and its children (includ‐
       ing the functions it calls).

       In the following	 description,  the
       current	scope is a currently- exe‐
       cuting function.	  Previous  scopes
       consist	of  that function's caller
       and so on,  back	 to  the  "global"
       scope,  where the shell is not exe‐
       cuting any shell function.   Conse‐
       quently,	 a  local  variable at the
       current scope  is  a  variable  de‐
       clared  using  the local or declare
       builtins in the	function  that	is
       currently executing.

       Local  variables "shadow" variables
       with the same name declared at pre‐
       vious scopes.  For instance, a  lo‐
       cal variable declared in a function
       hides a global variable of the same
       name:  references  and  assignments
       refer to the local variable,  leav‐
       ing the global variable unmodified.
       When   the  function  returns,  the
       global variable is once again visi‐
       ble.

       The shell uses dynamic  scoping	to
       control	 a  variable's	visibility
       within  functions.   With   dynamic
       scoping,	  visible   variables  and
       their values are a  result  of  the
       sequence	 of  function  calls  that
       caused execution to reach the  cur‐
       rent  function.	 The  value  of	 a
       variable that a function	 sees  de‐
       pends   on  its	value  within  its
       caller, if any, whether that caller
       is the "global"	scope  or  another
       shell  function.	  This is also the
       value that a local variable  decla‐
       ration  "shadows",  and	the  value
       that is restored when the  function
       returns.

       For  example,  if a variable var is
       declared	 as  local   in	  function
       func1,	and  func1  calls  another
       function func2, references  to  var
       made from within func2 will resolve
       to  the	local  variable	 var  from
       func1, shadowing any  global  vari‐
       able named var.

       The  unset  builtin also acts using
       the same dynamic scope: if a  vari‐
       able is local to the current scope,
       unset  will unset it; otherwise the
       unset will refer	 to  the  variable
       found  in  any calling scope as de‐
       scribed above.  If  a  variable	at
       the  current  local scope is unset,
       it will remain so (appearing as un‐
       set) until  it  is  reset  in  that
       scope  or  until	 the  function re‐
       turns.  Once the function  returns,
       any  instance  of the variable at a
       previous scope will become visible.
       If the unset acts on a variable	at
       a previous scope, any instance of a
       variable	 with  that  name that had
       been shadowed will  become  visible
       (see  below  how the localvar_unset
       shell option  changes  this  behav‐
       ior).

       The  FUNCNEST variable, if set to a
       numeric value greater than  0,  de‐
       fines  a	 maximum  function nesting
       level.  Function	 invocations  that
       exceed  the  limit cause the entire
       command to abort.

       If the builtin  command	return	is
       executed	 in  a function, the func‐
       tion completes  and  execution  re‐
       sumes  with  the next command after
       the function call.  Any command as‐
       sociated with the  RETURN  trap	is
       executed	 before execution resumes.
       When a function completes, the val‐
       ues of  the  positional	parameters
       and the special parameter # are re‐
       stored to the values they had prior
       to the function's execution.

       Function	 names and definitions may
       be listed with the -f option to the
       declare	or  typeset  builtin  com‐
       mands.  The -F option to declare or
       typeset	 will  list  the  function
       names  only  (and  optionally   the
       source file and line number, if the
       extdebug	 shell option is enabled).
       Functions may be exported  so  that
       child  shell  processes (those cre‐
       ated  when  executing  a	  separate
       shell   invocation)   automatically
       have them defined with the  -f  op‐
       tion  to	 the  export  builtin.	 A
       function definition may be  deleted
       using  the  -f  option to the unset
       builtin.

       Functions may  be  recursive.   The
       FUNCNEST	 variable  may	be used to
       limit the  depth	 of  the  function
       call  stack and restrict the number
       of function  invocations.   By  de‐
       fault,  no  limit is imposed on the
       number of recursive calls.

ARITHMETIC EVALUATION
       The shell allows arithmetic expres‐
       sions to be evaluated,  under  cer‐
       tain circumstances (see the let and
       declare	builtin	 commands,  the ((
       compound	 command,  and	Arithmetic
       Expansion).   Evaluation is done in
       fixed-width integers with no  check
       for  overflow, though division by 0
       is trapped and flagged as an error.
       The operators and their precedence,
       associativity, and values  are  the
       same  as	 in  the  C language.  The
       following  list	of  operators	is
       grouped into levels of equal-prece‐
       dence  operators.   The	levels are
       listed  in  order   of	decreasing
       precedence.

       id++ id--
	      variable	post-increment and
	      post-decrement
       - +    unary minus and plus
       ++id --id
	      variable	pre-increment  and
	      pre-decrement
       ! ~    logical and bitwise negation
       **     exponentiation
       * / %  multiplication,	 division,
	      remainder
       + -    addition, subtraction
       << >>  left   and   right   bitwise
	      shifts
       <= >= < >
	      comparison
       == !=  equality and inequality
       &      bitwise AND
       ^      bitwise exclusive OR
       |      bitwise OR
       &&     logical AND
       ||     logical OR
       expr?expr:expr
	      conditional operator
       = *= /= %= += -= <<= >>= &= ^= |=
	      assignment
       expr1 , expr2
	      comma

       Shell   variables  are  allowed	as
       operands;  parameter  expansion	is
       performed  before the expression is
       evaluated.  Within  an  expression,
       shell  variables may also be refer‐
       enced by name without using the pa‐
       rameter expansion syntax.  A  shell
       variable	 that  is  null	 or  unset
       evaluates to 0 when  referenced	by
       name  without  using  the parameter
       expansion syntax.  The value  of	 a
       variable	 is evaluated as an arith‐
       metic expression when it is  refer‐
       enced, or when a variable which has
       been  given  the	 integer attribute
       using  declare  -i  is  assigned	 a
       value.	A  null value evaluates to
       0.  A shell variable need not  have
       its  integer attribute turned on to
       be used in an expression.

       Integer constants follow the C lan‐
       guage definition, without  suffixes
       or  character constants.	 Constants
       with a leading 0 are interpreted as
       octal numbers.  A leading 0x or	0X
       denotes	 hexadecimal.	Otherwise,
       numbers	take  the  form	 [base#]n,
       where  the optional base is a deci‐
       mal number between 2 and 64  repre‐
       senting	the arithmetic base, and n
       is a number in that base.  If base#
       is omitted, then base 10	 is  used.
       When  specifying	 n, if a non-digit
       is  required,  the  digits  greater
       than  9 are represented by the low‐
       ercase letters, the uppercase  let‐
       ters,  @, and _, in that order.	If
       base is less than or equal  to  36,
       lowercase and uppercase letters may
       be  used	 interchangeably to repre‐
       sent numbers between 10 and 35.

       Operators are evaluated in order of
       precedence.    Sub-expressions	in
       parentheses are evaluated first and
       may  override  the precedence rules
       above.

CONDITIONAL EXPRESSIONS
       Conditional expressions are used by
       the [[  compound	 command  and  the
       test and [ builtin commands to test
       file  attributes and perform string
       and  arithmetic	comparisons.   The
       test and [ commands determine their
       behavior based on the number of ar‐
       guments;	 see  the  descriptions of
       those commands for any  other  com‐
       mand-specific actions.

       Expressions  are	 formed	 from  the
       following  unary	 or  binary   pri‐
       maries.	Bash handles several file‐
       names  specially when they are used
       in expressions.	If  the	 operating
       system  on  which  bash	is running
       provides these special files,  bash
       will  use  them;	 otherwise it will
       emulate them internally	with  this
       behavior:  If  any file argument to
       one of the primaries is of the form
       /dev/fd/n, then file  descriptor	 n
       is  checked.   If the file argument
       to one of the primaries is  one	of
       /dev/stdin,     /dev/stdout,	or
       /dev/stderr, file descriptor 0,	1,
       or 2, respectively, is checked.

       Unless  otherwise  specified,  pri‐
       maries that operate on files follow
       symbolic links and operate  on  the
       target of the link, rather than the
       link itself.

       When  used with [[, the < and > op‐
       erators sort lexicographically  us‐
       ing  the	 current locale.  The test
       command sorts using ASCII ordering.

       -a file
	      True if file exists.
       -b file
	      True if file exists and is a
	      block special file.
       -c file
	      True if file exists and is a
	      character special file.
       -d file
	      True if file exists and is a
	      directory.
       -e file
	      True if file exists.
       -f file
	      True if file exists and is a
	      regular file.
       -g file
	      True if file exists  and	is
	      set-group-id.
       -h file
	      True if file exists and is a
	      symbolic link.
       -k file
	      True  if file exists and its
	      ``sticky'' bit is set.
       -p file
	      True if file exists and is a
	      named pipe (FIFO).
       -r file
	      True if file exists  and	is
	      readable.
       -s file
	      True  if file exists and has
	      a size greater than zero.
       -t fd  True if file  descriptor	fd
	      is open and refers to a ter‐
	      minal.
       -u file
	      True  if file exists and its
	      set-user-id bit is set.
       -w file
	      True if file exists  and	is
	      writable.
       -x file
	      True  if	file exists and is
	      executable.
       -G file
	      True if file exists  and	is
	      owned by the effective group
	      id.
       -L file
	      True if file exists and is a
	      symbolic link.
       -N file
	      True  if file exists and has
	      been modified since  it  was
	      last read.
       -O file
	      True  if	file exists and is
	      owned by the effective  user
	      id.
       -S file
	      True if file exists and is a
	      socket.
       file1 -ef file2
	      True  if file1 and file2 re‐
	      fer to the same  device  and
	      inode numbers.
       file1 -nt file2
	      True  if file1 is newer (ac‐
	      cording	to    modification
	      date)   than  file2,  or	if
	      file1 exists and file2  does
	      not.
       file1 -ot file2
	      True  if file1 is older than
	      file2, or	 if  file2  exists
	      and file1 does not.
       -o optname
	      True  if	the  shell  option
	      optname is enabled.  See the
	      list of  options	under  the
	      description of the -o option
	      to the set builtin below.
       -v varname
	      True  if	the shell variable
	      varname is set (has been as‐
	      signed a value).
       -R varname
	      True if the  shell  variable
	      varname is set and is a name
	      reference.
       -z string
	      True if the length of string
	      is zero.
       string
       -n string
	      True if the length of string
	      is non-zero.

       string1 == string2
       string1 = string2
	      True   if	 the  strings  are
	      equal.   =  should  be  used
	      with  the	 test  command for
	      POSIX   conformance.    When
	      used  with  the  [[ command,
	      this performs pattern match‐
	      ing as described above (Com‐
	      pound Commands).

       string1 != string2
	      True if the strings are  not
	      equal.

       string1 < string2
	      True if string1 sorts before
	      string2 lexicographically.

       string1 > string2
	      True  if string1 sorts after
	      string2 lexicographically.

       arg1 OP arg2
	      OP is one of -eq, -ne,  -lt,
	      -le,  -gt,  or  -ge.   These
	      arithmetic binary	 operators
	      return true if arg1 is equal
	      to, not equal to, less than,
	      less   than   or	equal  to,
	      greater  than,  or   greater
	      than  or	equal to arg2, re‐
	      spectively.  Arg1	 and  arg2
	      may  be positive or negative
	      integers.	  When	used  with
	      the  [[  command,	 Arg1  and
	      Arg2 are evaluated as arith‐
	      metic    expressions    (see
	      ARITHMETIC	EVALUATION
	      above).

SIMPLE COMMAND EXPANSION
       When a simple command is	 executed,
       the  shell  performs  the following
       expansions, assignments, and  redi‐
       rections,  from	left  to right, in
       the following order.

       1.     The words	 that  the  parser
	      has  marked  as variable as‐
	      signments	 (those	 preceding
	      the  command name) and redi‐
	      rections are saved for later
	      processing.

       2.     The words that are not vari‐
	      able assignments or redirec‐
	      tions are expanded.  If  any
	      words  remain  after  expan‐
	      sion,  the  first	 word	is
	      taken  to be the name of the
	      command  and  the	 remaining
	      words are the arguments.

       3.     Redirections  are	 performed
	      as  described  above   under
	      REDIRECTION.

       4.     The text after the = in each
	      variable	assignment  under‐
	      goes tilde expansion,  para‐
	      meter   expansion,   command
	      substitution, arithmetic ex‐
	      pansion, and  quote  removal
	      before being assigned to the
	      variable.

       If  no  command	name  results, the
       variable	 assignments  affect   the
       current	shell environment.  In the
       case of such a  command	(one  that
       consists	 only of assignment state‐
       ments and redirections), assignment
       statements  are	performed   before
       redirections.  Otherwise, the vari‐
       ables  are added to the environment
       of the executed command and do  not
       affect  the  current shell environ‐
       ment.  If any  of  the  assignments
       attempts	 to  assign  a	value to a
       readonly variable, an error occurs,
       and the command exits with  a  non-
       zero status.

       If  no  command name results, redi‐
       rections are performed, but do  not
       affect  the  current shell environ‐
       ment.  A redirection  error  causes
       the command to exit with a non-zero
       status.

       If there is a command name left af‐
       ter  expansion,	execution proceeds
       as described below.  Otherwise, the
       command exits.  If one of  the  ex‐
       pansions	 contained  a command sub‐
       stitution, the exit status  of  the
       command	is  the exit status of the
       last  command   substitution   per‐
       formed.	 If  there were no command
       substitutions,  the  command  exits
       with a status of zero.

COMMAND EXECUTION
       After a command has been split into
       words,  if  it  results in a simple
       command and an optional list of ar‐
       guments, the following actions  are
       taken.

       If  the	command	 name  contains no
       slashes, the shell attempts to  lo‐
       cate  it.   If there exists a shell
       function by that name,  that  func‐
       tion  is invoked as described above
       in FUNCTIONS.  If the name does not
       match   a   function,   the   shell
       searches	 for  it  in  the  list of
       shell  builtins.	  If  a	 match	is
       found, that builtin is invoked.

       If  the	name  is  neither  a shell
       function nor a  builtin,	 and  con‐
       tains  no  slashes,  bash  searches
       each element of the PATH for a  di‐
       rectory	containing  an	executable
       file by that  name.   Bash  uses	 a
       hash  table  to	remember  the full
       pathnames of executable files  (see
       hash  under  SHELL BUILTIN COMMANDS
       below).	A full search of  the  di‐
       rectories in PATH is performed only
       if  the command is not found in the
       hash table.  If the search  is  un‐
       successful,  the shell searches for
       a defined shell function named com‐
       mand_not_found_handle.	 If   that
       function exists, it is invoked in a
       separate execution environment with
       the original command and the origi‐
       nal  command's arguments as its ar‐
       guments, and  the  function's  exit
       status  becomes	the exit status of
       that subshell.  If that function is
       not defined, the	 shell	prints	an
       error  message  and returns an exit
       status of 127.

       If the search is successful, or	if
       the  command  name  contains one or
       more slashes,  the  shell  executes
       the named program in a separate ex‐
       ecution environment.  Argument 0 is
       set  to the name given, and the re‐
       maining arguments  to  the  command
       are  set to the arguments given, if
       any.

       If this execution fails because the
       file is not in  executable  format,
       and the file is not a directory, it
       is  assumed to be a shell script, a
       file containing shell commands, and
       the shell creates a new instance of
       itself to execute  it.	This  sub‐
       shell reinitializes itself, so that
       the effect is as if a new shell had
       been  invoked to handle the script,
       with the exception that	the  loca‐
       tions of commands remembered by the
       parent  (see hash below under SHELL
       BUILTIN COMMANDS) are  retained	by
       the child.

       If  the program is a file beginning
       with #!, the remainder of the first
       line specifies an  interpreter  for
       the  program.   The  shell executes
       the specified interpreter on  oper‐
       ating  systems  that  do not handle
       this executable format  themselves.
       The  arguments  to  the interpreter
       consist of a single optional  argu‐
       ment following the interpreter name
       on  the	first line of the program,
       followed by the name  of	 the  pro‐
       gram, followed by the command argu‐
       ments, if any.

COMMAND EXECUTION ENVIRONMENT
       The shell has an execution environ‐
       ment, which consists of the follow‐
       ing:

       •      open  files inherited by the
	      shell at invocation, as mod‐
	      ified by	redirections  sup‐
	      plied to the exec builtin

       •      the  current  working direc‐
	      tory as set by cd, pushd, or
	      popd, or	inherited  by  the
	      shell at invocation

       •      the  file creation mode mask
	      as set by umask or inherited
	      from the shell's parent

       •      current traps set by trap

       •      shell  parameters	 that  are
	      set  by  variable assignment
	      or  with	set  or	 inherited
	      from  the	 shell's parent in
	      the environment

       •      shell functions defined dur‐
	      ing execution  or	 inherited
	      from  the	 shell's parent in
	      the environment

       •      options enabled  at  invoca‐
	      tion  (either  by default or
	      with command-line arguments)
	      or by set

       •      options enabled by shopt

       •      shell aliases  defined  with
	      alias

       •      various process IDs, includ‐
	      ing   those   of	background
	      jobs, the value of  $$,  and
	      the value of PPID

       When  a simple command other than a
       builtin or shell function is to	be
       executed,  it is invoked in a sepa‐
       rate  execution	environment   that
       consists	 of the following.  Unless
       otherwise noted, the values are in‐
       herited from the shell.

       •      the shell's open files, plus
	      any modifications and  addi‐
	      tions  specified by redirec‐
	      tions to the command

       •      the current  working  direc‐
	      tory

       •      the file creation mode mask

       •      shell  variables	and  func‐
	      tions  marked  for   export,
	      along   with  variables  ex‐
	      ported  for   the	  command,
	      passed in the environment

       •      traps  caught  by	 the shell
	      are reset to the values  in‐
	      herited	from  the  shell's
	      parent, and traps ignored by
	      the shell are ignored

       A command invoked in this  separate
       environment   cannot   affect   the
       shell's execution environment.

       A subshell is a copy of	the  shell
       process.

       Command	  substitution,	  commands
       grouped with parentheses, and asyn‐
       chronous commands are invoked in	 a
       subshell	 environment that is a du‐
       plicate of the  shell  environment,
       except  that  traps  caught  by the
       shell are reset to the values  that
       the shell inherited from its parent
       at  invocation.	 Builtin  commands
       that  are  invoked  as  part  of	 a
       pipeline	 are  also  executed  in a
       subshell environment.  Changes made
       to the subshell environment  cannot
       affect  the shell's execution envi‐
       ronment.

       Subshells spawned to  execute  com‐
       mand   substitutions   inherit  the
       value of the  -e	 option	 from  the
       parent  shell.	When  not in posix
       mode, bash clears the -e option	in
       such subshells.

       If a command is followed by a & and
       job  control is not active, the de‐
       fault standard input for	 the  com‐
       mand  is	 the empty file /dev/null.
       Otherwise, the invoked command  in‐
       herits  the file descriptors of the
       calling shell as modified by  redi‐
       rections.

ENVIRONMENT
       When  a	program	 is  invoked it is
       given an array  of  strings  called
       the environment.	 This is a list of
       name-value   pairs,   of	 the  form
       name=value.

       The shell provides several ways	to
       manipulate the environment.  On in‐
       vocation,  the  shell scans its own
       environment and creates a parameter
       for each name found,  automatically
       marking	it  for	 export	 to  child
       processes.  Executed  commands  in‐
       herit  the environment.	The export
       and declare -x commands allow para‐
       meters and functions to be added to
       and deleted from	 the  environment.
       If  the value of a parameter in the
       environment is  modified,  the  new
       value  becomes part of the environ‐
       ment, replacing the old.	 The envi‐
       ronment inherited by  any  executed
       command	consists  of  the  shell's
       initial environment,  whose  values
       may  be modified in the shell, less
       any pairs removed by the unset com‐
       mand, plus any  additions  via  the
       export and declare -x commands.

       The environment for any simple com‐
       mand  or	 function may be augmented
       temporarily by  prefixing  it  with
       parameter assignments, as described
       above in PARAMETERS.  These assign‐
       ment statements affect only the en‐
       vironment seen by that command.

       If  the	-k  option is set (see the
       set builtin  command  below),  then
       all   parameter	 assignments   are
       placed in  the  environment  for	 a
       command,	 not  just those that pre‐
       cede the command name.

       When bash invokes an external  com‐
       mand,  the variable _ is set to the
       full filename of	 the  command  and
       passed to that command in its envi‐
       ronment.

EXIT STATUS
       The exit status of an executed com‐
       mand  is	 the value returned by the
       waitpid system call  or	equivalent
       function.   Exit	 statuses fall be‐
       tween 0 and  255,  though,  as  ex‐
       plained	below,	the  shell may use
       values above 125	 specially.   Exit
       statuses	 from  shell  builtins and
       compound commands are also  limited
       to  this range.	Under certain cir‐
       cumstances, the shell will use spe‐
       cial values  to	indicate  specific
       failure modes.

       For the shell's purposes, a command
       which exits with a zero exit status
       has  succeeded.	 An exit status of
       zero indicates success.	A non-zero
       exit  status   indicates	  failure.
       When  a command terminates on a fa‐
       tal signal N, bash uses	the  value
       of 128+N as the exit status.

       If  a  command  is  not	found, the
       child process created to execute it
       returns a status of 127.	 If a com‐
       mand  is	 found	but  is	 not  exe‐
       cutable, the return status is 126.

       If  a  command  fails because of an
       error during expansion or  redirec‐
       tion,  the  exit	 status is greater
       than zero.

       Shell  builtin  commands	 return	 a
       status  of  0 (true) if successful,
       and non-zero (false)  if	 an  error
       occurs  while  they  execute.   All
       builtins return an exit status of 2
       to indicate incorrect usage, gener‐
       ally invalid options or missing ar‐
       guments.

       The exit status of the last command
       is available in the special parame‐
       ter $?.

       Bash itself returns the exit status
       of the last command  executed,  un‐
       less  a	syntax	error  occurs,	in
       which case it exits with a non-zero
       value.  See also the  exit  builtin
       command below.

SIGNALS
       When  bash  is  interactive, in the
       absence of any  traps,  it  ignores
       SIGTERM	(so  that  kill 0 does not
       kill  an	 interactive  shell),  and
       SIGINT  is  caught  and handled (so
       that the wait builtin is interrupt‐
       ible).  In all cases, bash  ignores
       SIGQUIT.	  If job control is in ef‐
       fect, bash ignores  SIGTTIN,  SIGT‐
       TOU, and SIGTSTP.

       Non-builtin  commands  run  by bash
       have signal  handlers  set  to  the
       values  inherited by the shell from
       its parent.  When  job  control	is
       not  in	effect,	 asynchronous com‐
       mands ignore SIGINT and SIGQUIT	in
       addition	 to  these  inherited han‐
       dlers.  Commands run as a result of
       command	substitution  ignore   the
       keyboard-generated job control sig‐
       nals SIGTTIN, SIGTTOU, and SIGTSTP.

       The shell exits by default upon re‐
       ceipt of a SIGHUP.  Before exiting,
       an  interactive	shell  resends the
       SIGHUP  to  all	jobs,  running	or
       stopped.	  Stopped  jobs	 are  sent
       SIGCONT to ensure that they receive
       the SIGHUP.  To prevent	the  shell
       from  sending  the signal to a par‐
       ticular job, it should  be  removed
       from the jobs table with the disown
       builtin (see SHELL BUILTIN COMMANDS
       below)  or  marked  to  not receive
       SIGHUP using disown -h.

       If the huponexit shell  option  has
       been  set  with shopt, bash sends a
       SIGHUP to all jobs when an interac‐
       tive login shell exits.

       If bash is waiting for a command to
       complete and receives a signal  for
       which a trap has been set, the trap
       will not be executed until the com‐
       mand completes.	When bash is wait‐
       ing for an asynchronous command via
       the  wait builtin, the reception of
       a signal for which a trap has  been
       set  will cause the wait builtin to
       return  immediately  with  an  exit
       status  greater	than  128, immedi‐
       ately after which the trap is  exe‐
       cuted.

       When  job  control  is not enabled,
       and bash is  waiting  for  a  fore‐
       ground  command	to  complete,  the
       shell  receives	keyboard-generated
       signals	such  as  SIGINT  (usually
       generated by ^C)	 that  users  com‐
       monly  intend  to send to that com‐
       mand.   This  happens  because  the
       shell  and  the	command are in the
       same process group as the terminal,
       and  ^C	 sends	 SIGINT	  to   all
       processes in that process group.

       When  bash  is  running without job
       control enabled and receives SIGINT
       while waiting for a foreground com‐
       mand, it	 waits	until  that  fore‐
       ground  command terminates and then
       decides what to do about	 the  SIG‐
       INT:

       1.     If  the  command	terminates
	      due to the SIGINT, bash con‐
	      cludes that the  user  meant
	      to  end  the  entire script,
	      and  acts	 on   the   SIGINT
	      (e.g.,  by  running a SIGINT
	      trap or exiting itself);

       2.     If the command does not ter‐
	      minate due  to  SIGINT,  the
	      program  handled	the SIGINT
	      itself and did not treat	it
	      as  a fatal signal.  In that
	      case, bash  does	not  treat
	      SIGINT  as  a  fatal signal,
	      either,	instead	  assuming
	      that  the SIGINT was used as
	      part of the program's normal
	      operation (e.g., emacs  uses
	      it  to  abort  editing  com‐
	      mands) or deliberately  dis‐
	      carded.	However, bash will
	      run any trap set on  SIGINT,
	      as  it  does  with any other
	      trapped signal  it  receives
	      while  it is waiting for the
	      foreground command  to  com‐
	      plete, for compatibility.

JOB CONTROL
       Job  control  refers to the ability
       to selectively stop  (suspend)  the
       execution of processes and continue
       (resume) their execution at a later
       point.	A  user	 typically employs
       this facility  via  an  interactive
       interface  supplied  jointly by the
       operating system kernel's  terminal
       driver and bash.

       The  shell  associates  a  job with
       each pipeline.  It keeps a table of
       currently executing jobs, which may
       be listed with  the  jobs  command.
       When  bash  starts  a job asynchro‐
       nously  (in  the	 background),	it
       prints a line that looks like:

	      [1] 25647

       indicating  that	 this  job  is job
       number 1 and that the process ID of
       the last process	 in  the  pipeline
       associated  with this job is 25647.
       All of the processes  in	 a  single
       pipeline	 are  members  of the same
       job.  Bash uses the job abstraction
       as the basis for job control.

       To facilitate the implementation of
       the user interface to job  control,
       the  operating system maintains the
       notion  of   a	current	  terminal
       process	group ID.  Members of this
       process	group	(processes   whose
       process	group  ID  is equal to the
       current terminal process group  ID)
       receive	keyboard-generated signals
       such as	SIGINT.	  These	 processes
       are  said  to be in the foreground.
       Background  processes   are   those
       whose process group ID differs from
       the  terminal's; such processes are
       immune to  keyboard-generated  sig‐
       nals.   Only  foreground	 processes
       are allowed to read from or, if the
       user so specifies with stty tostop,
       write to the terminal.	Background
       processes  which	 attempt  to  read
       from (write to when stty tostop	is
       in  effect) the terminal are sent a
       SIGTTIN	(SIGTTOU)  signal  by  the
       kernel's	 terminal  driver,  which,
       unless	caught,	   suspends    the
       process.

       If  the	operating  system on which
       bash is running supports	 job  con‐
       trol,  bash  contains facilities to
       use it.	Typing the suspend charac‐
       ter (typically ^Z, Control-Z) while
       a process is  running  causes  that
       process	to  be stopped and returns
       control to bash.	  Typing  the  de‐
       layed  suspend character (typically
       ^Y, Control-Y) causes  the  process
       to  be  stopped when it attempts to
       read input from the  terminal,  and
       control	to  be	returned  to bash.
       The user may  then  manipulate  the
       state  of  this	job,  using the bg
       command to continue it in the back‐
       ground, the fg command to  continue
       it  in  the foreground, or the kill
       command to kill it.  A ^Z takes ef‐
       fect immediately, and has the addi‐
       tional side effect of causing pend‐
       ing output and typeahead to be dis‐
       carded.

       There are a number of ways to refer
       to a job in the shell.  The charac‐
       ter % introduces a  job	specifica‐
       tion  (jobspec).	  Job number n may
       be referred to as %n.   A  job  may
       also  be referred to using a prefix
       of the name used to  start  it,	or
       using  a	 substring that appears in
       its command line.  For example, %ce
       refers to a stopped job whose  com‐
       mand  name  begins  with	 ce.  If a
       prefix matches more than	 one  job,
       bash reports an error.  Using %?ce,
       on  the	other  hand, refers to any
       job containing the string ce in its
       command	line.	If  the	 substring
       matches more than one job, bash re‐
       ports an error.	The symbols %% and
       %+  refer  to the shell's notion of
       the current job, which is the  last
       job  stopped  while  it	was in the
       foreground or started in the  back‐
       ground.	 The  previous	job may be
       referenced using %-.  If	 there	is
       only  a	single	job, %+ and %- can
       both be used to refer to that  job.
       In output pertaining to jobs (e.g.,
       the  output  of	the jobs command),
       the current job is  always  flagged
       with a +, and the previous job with
       a  -.  A single % (with no accompa‐
       nying   job   specification)   also
       refers to the current job.

       Simply  naming a job can be used to
       bring it into the foreground: %1 is
       a synonym for ``fg  %1'',  bringing
       job  1 from the background into the
       foreground.   Similarly,	 ``%1  &''
       resumes	job  1	in the background,
       equivalent to ``bg %1''.

       The shell learns immediately  when‐
       ever  a	job  changes  state.  Nor‐
       mally, bash waits until it is about
       to print a prompt before	 reporting
       changes	in a job's status so as to
       not interrupt any other output.	If
       the -b option to	 the  set  builtin
       command	is  enabled,  bash reports
       such changes immediately.  Any trap
       on SIGCHLD  is  executed	 for  each
       child that exits.

       If  an attempt to exit bash is made
       while jobs are stopped (or, if  the
       checkjobs shell option has been en‐
       abled using the shopt builtin, run‐
       ning),  the  shell prints a warning
       message, and, if the checkjobs  op‐
       tion is enabled, lists the jobs and
       their  statuses.	  The jobs command
       may then be used to  inspect  their
       status.	 If  a	second	attempt to
       exit is made without an intervening
       command, the shell does	not  print
       another	warning,  and  any stopped
       jobs are terminated.

       When the shell is waiting for a job
       or process using the wait  builtin,
       and  job	 control  is enabled, wait
       will return when	 the  job  changes
       state. The -f option causes wait to
       wait  until the job or process ter‐
       minates before returning.

PROMPTING
       When executing interactively,  bash
       displays	 the  primary  prompt  PS1
       when it is ready to read a command,
       and the secondary prompt	 PS2  when
       it  needs  more input to complete a
       command.	 Bash displays	PS0  after
       it  reads a command but before exe‐
       cuting it.  Bash	 displays  PS4	as
       described above before tracing each
       command	when  the -x option is en‐
       abled.  Bash  allows  these  prompt
       strings to be customized by insert‐
       ing  a  number of backslash-escaped
       special characters that are decoded
       as follows:
	      \a     an ASCII bell charac‐
		     ter (07)
	      \d     the date in  "Weekday
		     Month   Date"  format
		     (e.g., "Tue May 26")
	      \D{format}
		     the format is  passed
		     to	  strftime(3)  and
		     the  result  is   in‐
		     serted    into    the
		     prompt   string;	an
		     empty  format results
		     in a  locale-specific
		     time  representation.
		     The  braces  are  re‐
		     quired
	      \e     an ASCII escape char‐
		     acter (033)
	      \h     the  hostname  up	to
		     the first `.'
	      \H     the hostname
	      \j     the  number  of  jobs
		     currently	managed by
		     the shell
	      \l     the basename  of  the
		     shell's  terminal de‐
		     vice name
	      \n     newline
	      \r     carriage return
	      \s     the   name	  of   the
		     shell,  the  basename
		     of	 $0  (the  portion
		     following	the  final
		     slash)
	      \t     the current  time	in
		     24-hour HH:MM:SS for‐
		     mat
	      \T     the  current  time in
		     12-hour HH:MM:SS for‐
		     mat
	      \@     the current  time	in
		     12-hour am/pm format
	      \A     the  current  time in
		     24-hour HH:MM format
	      \u     the username  of  the
		     current user
	      \v     the  version  of bash
		     (e.g., 2.00)
	      \V     the release of  bash,
		     version + patch level
		     (e.g., 2.00.0)
	      \w     the  value of the PWD
		     shell	  variable
		     ($PWD),   with  $HOME
		     abbreviated  with	 a
		     tilde (uses the value
		     of the PROMPT_DIRTRIM
		     variable)
	      \W     the basename of $PWD,
		     with  $HOME  abbrevi‐
		     ated with a tilde
	      \!     the history number of
		     this command
	      \#     the command number of
		     this command
	      \$     if the effective  UID
		     is	 0, a #, otherwise
		     a $
	      \nnn   the character  corre‐
		     sponding to the octal
		     number nnn
	      \\     a backslash
	      \[     begin  a  sequence of
		     non-printing  charac‐
		     ters,  which could be
		     used to embed a  ter‐
		     minal   control   se‐
		     quence    into    the
		     prompt
	      \]     end   a  sequence	of
		     non-printing  charac‐
		     ters

       The  command number and the history
       number are usually  different:  the
       history	number of a command is its
       position in the history list, which
       may include commands restored  from
       the  history  file (see HISTORY be‐
       low), while the command	number	is
       the  position  in  the  sequence of
       commands executed during	 the  cur‐
       rent   shell  session.	After  the
       string is decoded, it  is  expanded
       via  parameter  expansion,  command
       substitution, arithmetic expansion,
       and quote removal, subject  to  the
       value  of  the promptvars shell op‐
       tion (see the  description  of  the
       shopt  command  under SHELL BUILTIN
       COMMANDS below).	 This can have un‐
       wanted side effects if escaped por‐
       tions of the string  appear  within
       command	 substitution  or  contain
       characters special to  word  expan‐
       sion.

READLINE
       This  is	 the  library that handles
       reading input when using an  inter‐
       active  shell, unless the --noedit‐
       ing option is given at shell  invo‐
       cation.	 Line editing is also used
       when using the  -e  option  to  the
       read builtin.  By default, the line
       editing	commands  are  similar	to
       those of Emacs.	 A  vi-style  line
       editing	interface  is  also avail‐
       able.  Line editing can be  enabled
       at  any	time using the -o emacs or
       -o vi options to	 the  set  builtin
       (see SHELL BUILTIN COMMANDS below).
       To  turn off line editing after the
       shell is running, use the +o  emacs
       or   +o	 vi  options  to  the  set
       builtin.

   Readline Notation
       In this	section,  the  Emacs-style
       notation	 is  used  to  denote key‐
       strokes.	 Control keys are  denoted
       by  C-key,  e.g.,  C-n  means  Con‐
       trol-N.	Similarly, meta	 keys  are
       denoted	by  M-key,  so	M-x  means
       Meta-X.	(On  keyboards	without	 a
       meta  key,  M-x	means ESC x, i.e.,
       press the Escape	 key  then  the	 x
       key.   This makes ESC the meta pre‐
       fix.  The combination  M-C-x  means
       ESC-Control-x,  or press the Escape
       key then hold the Control key while
       pressing the x key.)

       Readline commands may be given  nu‐
       meric arguments, which normally act
       as a repeat count.  Sometimes, how‐
       ever,  it  is the sign of the argu‐
       ment that is significant.   Passing
       a  negative  argument  to a command
       that acts in the forward	 direction
       (e.g.,  kill-line) causes that com‐
       mand to act in  a  backward  direc‐
       tion.  Commands whose behavior with
       arguments  deviates  from  this are
       noted below.

       When  a	command	 is  described	as
       killing	text,  the text deleted is
       saved for possible future retrieval
       (yanking).   The	 killed	 text	is
       saved  in a kill ring.  Consecutive
       kills cause the text to be  accumu‐
       lated  into  one unit, which can be
       yanked all at once.  Commands which
       do  not	kill  text  separate   the
       chunks of text on the kill ring.

   Readline Initialization
       Readline	 is  customized by putting
       commands in an initialization  file
       (the  inputrc  file).   The name of
       this file is taken from	the  value
       of  the	INPUTRC variable.  If that
       variable is unset, the  default	is
       ~/.inputrc.  If that file  does not
       exist  or cannot be read, the ulti‐
       mate default is /etc/inputrc.  When
       a program which uses  the  readline
       library	starts up, the initializa‐
       tion file  is  read,  and  the  key
       bindings	 and  variables	 are  set.
       There are only  a  few  basic  con‐
       structs	allowed	 in  the  readline
       initialization file.   Blank  lines
       are  ignored.  Lines beginning with
       a # are comments.  Lines	 beginning
       with  a $ indicate conditional con‐
       structs.	 Other	lines  denote  key
       bindings and variable settings.

       The  default  key-bindings  may	be
       changed	with  an   inputrc   file.
       Other  programs	that  use this li‐
       brary may add  their  own  commands
       and bindings.

       For example, placing

	      M-Control-u: universal-argu‐
	      ment
       or
	      C-Meta-u: universal-argument
       into  the  inputrc would make M-C-u
       execute the readline  command  uni‐
       versal-argument.

       The  following  symbolic	 character
       names are recognized: RUBOUT,  DEL,
       ESC,  LFD,  NEWLINE,  RET,  RETURN,
       SPC, SPACE, and TAB.

       In addition to command names, read‐
       line allows keys to be bound  to	 a
       string  that  is	 inserted when the
       key is pressed (a macro).

   Readline Key Bindings
       The  syntax  for	 controlling   key
       bindings	 in  the  inputrc  file is
       simple.	All that  is  required	is
       the name of the command or the text
       of  a  macro  and a key sequence to
       which it should be bound.  The name
       may be  specified  in  one  of  two
       ways:  as a symbolic key name, pos‐
       sibly with Meta- or  Control-  pre‐
       fixes, or as a key sequence.

       When  using  the form keyname:func‐
       tion-name or macro, keyname is  the
       name  of	 a key spelled out in Eng‐
       lish.  For example:

	      Control-u:   universal-argu‐
	      ment
	      Meta-Rubout:  backward-kill-
	      word
	      Control-o: "> output"

       In the above example, C-u is  bound
       to the function universal-argument,
       M-DEL  is  bound	 to  the  function
       backward-kill-word,  and	  C-o	is
       bound to run the macro expressed on
       the  right  hand	 side (that is, to
       insert the text ``>  output''  into
       the line).

       In  the second form, "keyseq":func‐
       tion-name or macro, keyseq  differs
       from  keyname above in that strings
       denoting an entire key sequence may
       be specified  by	 placing  the  se‐
       quence  within double quotes.  Some
       GNU Emacs style key escapes can	be
       used,  as in the following example,
       but the	symbolic  character  names
       are not recognized.

	      "\C-u": universal-argument
	      "\C-x\C-r":
	      re-read-init-file
	      "\e[11~": "Function Key 1"

       In this example, C-u is again bound
       to the function universal-argument.
       C-x  C-r	 is  bound to the function
       re-read-init-file, and ESC [ 1 1	 ~
       is bound to insert the text ``Func‐
       tion Key 1''.

       The full set of GNU Emacs style es‐
       cape sequences is
	      \C-    control prefix
	      \M-    meta prefix
	      \e     an escape character
	      \\     backslash
	      \"     literal "
	      \'     literal '

       In  addition to the GNU Emacs style
       escape sequences, a second  set	of
       backslash escapes is available:
	      \a     alert (bell)
	      \b     backspace
	      \d     delete
	      \f     form feed
	      \n     newline
	      \r     carriage return
	      \t     horizontal tab
	      \v     vertical tab
	      \nnn   the eight-bit charac‐
		     ter  whose	 value	is
		     the octal	value  nnn
		     (one to three digits)
	      \xHH   the eight-bit charac‐
		     ter  whose	 value	is
		     the hexadecimal value
		     HH (one  or  two  hex
		     digits)

       When  entering the text of a macro,
       single or  double  quotes  must	be
       used  to	 indicate  a macro defini‐
       tion.  Unquoted text is assumed	to
       be  a  function name.  In the macro
       body,  the  backslash  escapes  de‐
       scribed	above are expanded.  Back‐
       slash will quote any other  charac‐
       ter  in the macro text, including "
       and '.

       Bash allows  the	 current  readline
       key  bindings  to  be  displayed or
       modified with the bind builtin com‐
       mand.   The  editing  mode  may	be
       switched	 during interactive use by
       using the  -o  option  to  the  set
       builtin	command (see SHELL BUILTIN
       COMMANDS below).

   Readline Variables
       Readline has variables that can	be
       used  to	 further customize its be‐
       havior.	A variable may be  set	in
       the  inputrc  file with a statement
       of the form

	      set variable-name value
       or using the bind  builtin  command
       (see SHELL BUILTIN COMMANDS below).

       Except  where noted, readline vari‐
       ables can take the values On or Off
       (without regard to case).  Unrecog‐
       nized variable names  are  ignored.
       When  a	variable  value	 is  read,
       empty or null values,  "on"  (case-
       insensitive),  and  "1" are equiva‐
       lent to On.  All other  values  are
       equivalent  to  Off.  The variables
       and their default values are:

       active-region-start-color
	      A string variable that  con‐
	      trols  the  text	color  and
	      background  when	displaying
	      the  text	 in the active re‐
	      gion (see the description of
	      enable-active-region below).
	      This string must not take up
	      any physical character posi‐
	      tions on the display, so	it
	      should  consist only of ter‐
	      minal escape sequences.	It
	      is  output  to  the terminal
	      before displaying	 the  text
	      in  the active region.  This
	      variable is reset to the de‐
	      fault  value  whenever   the
	      terminal	type changes.  The
	      default value is the  string
	      that  puts  the  terminal in
	      standout mode,  as  obtained
	      from the terminal's terminfo
	      description.  A sample value
	      might be "\e[01;33m".
       active-region-end-color
	      A	 string variable that "un‐
	      does"  the  effects  of  ac‐
	      tive-region-start-color  and
	      restores	"normal"  terminal
	      display	appearance   after
	      displaying text in  the  ac‐
	      tive  region.   This  string
	      must not take up any  physi‐
	      cal  character  positions on
	      the display,  so	it  should
	      consist only of terminal es‐
	      cape  sequences.	It is out‐
	      put to  the  terminal  after
	      displaying  the  text in the
	      active region.   This  vari‐
	      able is reset to the default
	      value  whenever the terminal
	      type changes.   The  default
	      value is the string that re‐
	      stores   the  terminal  from
	      standout mode,  as  obtained
	      from the terminal's terminfo
	      description.  A sample value
	      might be "\e[0m".
       bell-style (audible)
	      Controls	what  happens when
	      readline wants to	 ring  the
	      terminal	bell.	If  set to
	      none, readline  never  rings
	      the  bell.   If set to visi‐
	      ble, readline uses a visible
	      bell if  one  is	available.
	      If  set to audible, readline
	      attempts to ring the  termi‐
	      nal's bell.
       bind-tty-special-chars (On)
	      If  set  to On, readline at‐
	      tempts to bind  the  control
	      characters treated specially
	      by   the	kernel's  terminal
	      driver  to  their	  readline
	      equivalents.
       blink-matching-paren (Off)
	      If  set  to On, readline at‐
	      tempts to briefly	 move  the
	      cursor  to an opening paren‐
	      thesis when a closing paren‐
	      thesis is inserted.
       colored-completion-prefix (Off)
	      If set to On,  when  listing
	      completions,  readline  dis‐
	      plays the common	prefix	of
	      the  set of possible comple‐
	      tions  using   a	 different
	      color.   The  color  defini‐
	      tions  are  taken	 from  the
	      value of the LS_COLORS envi‐
	      ronment  variable.  If there
	      is  a  color  definition	in
	      $LS_COLORS  for  the  custom
	      suffix	"readline-colored-
	      completion-prefix", readline
	      uses this color for the com‐
	      mon  prefix  instead  of its
	      default.
       colored-stats (Off)
	      If set to On, readline  dis‐
	      plays  possible  completions
	      using  different	colors	to
	      indicate	their  file  type.
	      The  color  definitions  are
	      taken  from the value of the
	      LS_COLORS environment  vari‐
	      able.
       comment-begin (``#'')
	      The  string that is inserted
	      when   the   readline    in‐
	      sert-comment command is exe‐
	      cuted.	This   command	is
	      bound to M-# in  emacs  mode
	      and to # in vi command mode.
       completion-display-width (-1)
	      The number of screen columns
	      used   to	 display  possible
	      matches when performing com‐
	      pletion.	The value  is  ig‐
	      nored  if	 it is less than 0
	      or greater than the terminal
	      screen width.  A value of	 0
	      will  cause  matches  to	be
	      displayed one per line.  The
	      default value is -1.
       completion-ignore-case (Off)
	      If set to On, readline  per‐
	      forms  filename matching and
	      completion in a  case-insen‐
	      sitive fashion.
       completion-map-case (Off)
	      If  set  to  On, and comple‐
	      tion-ignore-case is enabled,
	      readline treats hyphens  (-)
	      and   underscores	  (_)	as
	      equivalent  when	performing
	      case-insensitive	  filename
	      matching and completion.
       completion-prefix-display-length
       (0)
	      The length in characters	of
	      the  common prefix of a list
	      of possible completions that
	      is displayed without modifi‐
	      cation.  When set to a value
	      greater  than  zero,  common
	      prefixes	longer	than  this
	      value are replaced  with	an
	      ellipsis	 when	displaying
	      possible completions.
       completion-query-items (100)
	      This  determines	when   the
	      user  is queried about view‐
	      ing the number  of  possible
	      completions generated by the
	      possible-completions    com‐
	      mand.  It may be set to  any
	      integer  value  greater than
	      or equal to  zero.   If  the
	      number  of  possible comple‐
	      tions  is	 greater  than	or
	      equal  to	 the value of this
	      variable, readline will  ask
	      whether	or  not	 the  user
	      wishes to view them;  other‐
	      wise  they are simply listed
	      on  the  terminal.   A  zero
	      value  means readline should
	      never ask;  negative  values
	      are treated as zero.
       convert-meta (On)
	      If  set to On, readline will
	      convert characters with  the
	      eighth  bit  set to an ASCII
	      key  sequence  by	 stripping
	      the eighth bit and prefixing
	      an  escape character (in ef‐
	      fect, using  escape  as  the
	      meta  prefix).   The default
	      is On, but readline will set
	      it to Off if the locale con‐
	      tains eight-bit  characters.
	      This  variable  is dependent
	      on the LC_CTYPE locale cate‐
	      gory, and may change if  the
	      locale is changed.
       disable-completion (Off)
	      If  set to On, readline will
	      inhibit	word   completion.
	      Completion  characters  will
	      be inserted into the line as
	      if they had been	mapped	to
	      self-insert.
       echo-control-characters (On)
	      When set to On, on operating
	      systems  that  indicate they
	      support it, readline  echoes
	      a character corresponding to
	      a	 signal generated from the
	      keyboard.
       editing-mode (emacs)
	      Controls	whether	  readline
	      begins  with  a  set  of key
	      bindings similar to Emacs or
	      vi.  editing-mode can be set
	      to either emacs or vi.
       emacs-mode-string (@)
	      If  the  show-mode-in-prompt
	      variable	is  enabled,  this
	      string is displayed  immedi‐
	      ately  before  the last line
	      of the primary  prompt  when
	      emacs  editing  mode  is ac‐
	      tive.  The value is expanded
	      like a key binding,  so  the
	      standard	set  of	 meta- and
	      control prefixes	and  back‐
	      slash  escape  sequences	is
	      available.  Use the  \1  and
	      \2  escapes to begin and end
	      sequences	 of   non-printing
	      characters,   which  can	be
	      used  to	embed  a  terminal
	      control  sequence	 into  the
	      mode string.
       enable-active-region (On)
	      The  point  is  the  current
	      cursor  position,	 and  mark
	      refers to a saved cursor po‐
	      sition.	The  text  between
	      the  point  and  mark is re‐
	      ferred  to  as  the  region.
	      When this variable is set to
	      On,  readline allows certain
	      commands	to  designate  the
	      region  as active.  When the
	      region is	 active,  readline
	      highlights  the  text in the
	      region using  the	 value	of
	      the		active-re‐
	      gion-start-color, which  de‐
	      faults  to  the  string that
	      enables	 the	terminal's
	      standout	mode.	The active
	      region shows  the	 text  in‐
	      serted   by  bracketed-paste
	      and any matching text  found
	      by  incremental  and non-in‐
	      cremental history searches.
       enable-bracketed-paste (On)
	      When  set	 to  On,  readline
	      configures  the  terminal to
	      insert each paste	 into  the
	      editing  buffer  as a single
	      string  of  characters,  in‐
	      stead of treating each char‐
	      acter as if it had been read
	      from   the  keyboard.   This
	      prevents readline from  exe‐
	      cuting  any editing commands
	      bound to key  sequences  ap‐
	      pearing in the pasted text.
       enable-keypad (Off)
	      When  set	 to  On,  readline
	      will try to enable  the  ap‐
	      plication	 keypad when it is
	      called.  Some  systems  need
	      this  to	enable	the  arrow
	      keys.
       enable-meta-key (On)
	      When  set	 to  On,  readline
	      will  try to enable any meta
	      modifier	key  the  terminal
	      claims to support when it is
	      called.	On many terminals,
	      the meta key is used to send
	      eight-bit characters.
       expand-tilde (Off)
	      If set to On,  tilde  expan‐
	      sion is performed when read‐
	      line  attempts  word comple‐
	      tion.
       history-preserve-point (Off)
	      If set to	 On,  the  history
	      code attempts to place point
	      at the same location on each
	      history  line retrieved with
	      previous-history	or   next-
	      history.
       history-size (unset)
	      Set  the	maximum	 number of
	      history entries saved in the
	      history  list.   If  set	to
	      zero,  any  existing history
	      entries are deleted  and	no
	      new  entries  are saved.	If
	      set to  a	 value	less  than
	      zero,  the number of history
	      entries is not limited.	By
	      default,	the number of his‐
	      tory entries is set  to  the
	      value  of the HISTSIZE shell
	      variable.	 If an attempt	is
	      made  to set history-size to
	      a	 non-numeric  value,   the
	      maximum  number  of  history
	      entries will be set to 500.
       horizontal-scroll-mode (Off)
	      When set to On, makes  read‐
	      line  use	 a single line for
	      display, scrolling the input
	      horizontally  on	a   single
	      screen  line when it becomes
	      longer than the screen width
	      rather than  wrapping  to	 a
	      new  line.   This setting is
	      automatically  enabled   for
	      terminals of height 1.
       input-meta (Off)
	      If  set to On, readline will
	      enable eight-bit input (that
	      is, it will  not	strip  the
	      eighth  bit from the charac‐
	      ters it  reads),	regardless
	      of  what the terminal claims
	      it can  support.	 The  name
	      meta-flag	 is  a synonym for
	      this variable.  The  default
	      is  Off,	but  readline will
	      set it to On if  the  locale
	      contains	eight-bit  charac‐
	      ters.  This variable is  de‐
	      pendent  on the LC_CTYPE lo‐
	      cale   category,	 and   may
	      change   if  the	locale	is
	      changed.
       isearch-terminators (``C-[C-J'')
	      The  string  of	characters
	      that should terminate an in‐
	      cremental	  search   without
	      subsequently  executing  the
	      character	 as a command.	If
	      this variable has	 not  been
	      given  a	value, the charac‐
	      ters ESC and C-J will termi‐
	      nate an incremental search.
       keymap (emacs)
	      Set  the	current	  readline
	      keymap.	The  set  of valid
	      keymap   names   is   emacs,
	      emacs-standard,  emacs-meta,
	      emacs-ctlx, vi,  vi-command,
	      and vi-insert.  vi is equiv‐
	      alent  to	 vi-command; emacs
	      is equivalent to emacs-stan‐
	      dard.  The default value	is
	      emacs;  the  value  of edit‐
	      ing-mode	also  affects  the
	      default keymap.
       keyseq-timeout (500)
	      Specifies the duration read‐
	      line will wait for a charac‐
	      ter  when reading an ambigu‐
	      ous key sequence	(one  that
	      can  form a complete key se‐
	      quence using the input  read
	      so  far,	or  can take addi‐
	      tional input to  complete	 a
	      longer key sequence).  If no
	      input is received within the
	      timeout,	readline  will use
	      the shorter but complete key
	      sequence.	  The	value	is
	      specified	 in  milliseconds,
	      so a  value  of  1000  means
	      that  readline will wait one
	      second for additional input.
	      If this variable is set to a
	      value less than or equal	to
	      zero,  or	 to  a non-numeric
	      value,  readline	will  wait
	      until another key is pressed
	      to decide which key sequence
	      to complete.
       mark-directories (On)
	      If  set to On, completed di‐
	      rectory names have  a  slash
	      appended.
       mark-modified-lines (Off)
	      If  set to On, history lines
	      that have been modified  are
	      displayed	 with  a preceding
	      asterisk (*).
       mark-symlinked-directories (Off)
	      If  set  to  On,	 completed
	      names   which  are  symbolic
	      links to directories have	 a
	      slash  appended  (subject to
	      the value	 of  mark-directo‐
	      ries).
       match-hidden-files (On)
	      This  variable,  when set to
	      On, causes readline to match
	      files whose names begin with
	      a `.'  (hidden  files)  when
	      performing  filename comple‐
	      tion.  If set  to	 Off,  the
	      leading `.' must be supplied
	      by  the user in the filename
	      to be completed.
       menu-complete-display-prefix (Off)
	      If set to On,  menu  comple‐
	      tion   displays  the  common
	      prefix of the list of possi‐
	      ble completions  (which  may
	      be   empty)  before  cycling
	      through the list.
       output-meta (Off)
	      If set to On, readline  will
	      display  characters with the
	      eighth  bit   set	  directly
	      rather  than  as a meta-pre‐
	      fixed escape sequence.   The
	      default is Off, but readline
	      will set it to On if the lo‐
	      cale    contains	 eight-bit
	      characters.   This  variable
	      is dependent on the LC_CTYPE
	      locale   category,  and  may
	      change  if  the  locale	is
	      changed.
       page-completions (On)
	      If  set to On, readline uses
	      an internal more-like  pager
	      to  display  a  screenful of
	      possible	completions  at	 a
	      time.
       print-completions-horizontally
       (Off)
	      If  set to On, readline will
	      display	completions   with
	      matches  sorted horizontally
	      in    alphabetical    order,
	      rather than down the screen.
       revert-all-at-newline (Off)
	      If  set to On, readline will
	      undo all changes to  history
	      lines  before returning when
	      accept-line is executed.	By
	      default, history	lines  may
	      be modified and retain indi‐
	      vidual   undo  lists  across
	      calls to readline.
       show-all-if-ambiguous (Off)
	      This alters the default  be‐
	      havior   of  the	completion
	      functions.  If  set  to  On,
	      words  which  have more than
	      one   possible	completion
	      cause   the  matches  to	be
	      listed  immediately  instead
	      of ringing the bell.
       show-all-if-unmodified (Off)
	      This  alters the default be‐
	      havior  of  the	completion
	      functions in a fashion simi‐
	      lar  to  show-all-if-ambigu‐
	      ous.  If set  to	On,  words
	      which  have  more	 than  one
	      possible completion  without
	      any possible partial comple‐
	      tion  (the  possible comple‐
	      tions don't share	 a  common
	      prefix) cause the matches to
	      be  listed  immediately  in‐
	      stead of ringing the bell.
       show-mode-in-prompt (Off)
	      If set to On, add	 a  string
	      to   the	beginning  of  the
	      prompt indicating the  edit‐
	      ing mode: emacs, vi command,
	      or  vi  insertion.  The mode
	      strings  are   user-settable
	      (e.g., emacs-mode-string).
       skip-completed-text (Off)
	      If  set  to  On, this alters
	      the default  completion  be‐
	      havior when inserting a sin‐
	      gle  match  into	the  line.
	      It's only active	when  per‐
	      forming  completion  in  the
	      middle of a  word.   If  en‐
	      abled, readline does not in‐
	      sert   characters	 from  the
	      completion that match  char‐
	      acters  after  point  in the
	      word  being  completed,	so
	      portions of the word follow‐
	      ing  the	cursor are not du‐
	      plicated.
       vi-cmd-mode-string ((cmd))
	      If  the  show-mode-in-prompt
	      variable	is  enabled,  this
	      string is displayed  immedi‐
	      ately  before  the last line
	      of the primary  prompt  when
	      vi  editing  mode	 is active
	      and in  command  mode.   The
	      value is expanded like a key
	      binding, so the standard set
	      of  meta-	 and  control pre‐
	      fixes and	 backslash  escape
	      sequences is available.  Use
	      the \1 and \2 escapes to be‐
	      gin  and	end  sequences	of
	      non-printing     characters,
	      which can be used to embed a
	      terminal	 control  sequence
	      into the mode string.
       vi-ins-mode-string ((ins))
	      If  the  show-mode-in-prompt
	      variable	is  enabled,  this
	      string is displayed  immedi‐
	      ately  before  the last line
	      of the primary  prompt  when
	      vi  editing  mode	 is active
	      and in insertion mode.   The
	      value is expanded like a key
	      binding, so the standard set
	      of  meta-	 and  control pre‐
	      fixes and	 backslash  escape
	      sequences is available.  Use
	      the \1 and \2 escapes to be‐
	      gin  and	end  sequences	of
	      non-printing     characters,
	      which can be used to embed a
	      terminal	 control  sequence
	      into the mode string.
       visible-stats (Off)
	      If set to	 On,  a	 character
	      denoting	a  file's  type as
	      reported by stat(2)  is  ap‐
	      pended  to the filename when
	      listing	possible   comple‐
	      tions.

   Readline Conditional Constructs
       Readline implements a facility sim‐
       ilar  in	 spirit to the conditional
       compilation features of the C  pre‐
       processor which allows key bindings
       and  variable  settings	to be per‐
       formed  as  the	result	of  tests.
       There  are  four	 parser directives
       used.

       $if    The  $if	construct   allows
	      bindings to be made based on
	      the editing mode, the termi‐
	      nal  being  used, or the ap‐
	      plication	 using	 readline.
	      The  text of the test, after
	      any comparison operator,
	       extends to the end  of  the
	      line;    unless	 otherwise
	      noted, no characters are re‐
	      quired to isolate it.

	      mode   The mode= form of the
		     $if directive is used
		     to test whether read‐
		     line is in	 emacs	or
		     vi mode.  This may be
		     used  in  conjunction
		     with the  set  keymap
		     command,	 for   in‐
		     stance, to set  bind‐
		     ings      in      the
		     emacs-standard    and
		     emacs-ctlx	   keymaps
		     only if  readline	is
		     starting out in emacs
		     mode.

	      term   The term= form may be
		     used  to include ter‐
		     minal-specific    key
		     bindings,	perhaps to
		     bind  the	 key   se‐
		     quences output by the
		     terminal's	  function
		     keys.   The  word	on
		     the right side of the
		     =	is  tested against
		     both the full name of
		     the terminal and  the
		     portion of the termi‐
		     nal  name	before the
		     first -.  This allows
		     sun to match both sun
		     and sun-cmd, for  in‐
		     stance.

	      version
		     The  version test may
		     be	 used  to  perform
		     comparisons   against
		     specific	  readline
		     versions.	 The  ver‐
		     sion expands  to  the
		     current readline ver‐
		     sion.    The  set	of
		     comparison	 operators
		     includes =, (and ==),
		     !=, <=, >=, <, and >.
		     The   version  number
		     supplied on the right
		     side of the  operator
		     consists  of  a major
		     version  number,	an
		     optional	   decimal
		     point,  and  an   op‐
		     tional  minor version
		     (e.g., 7.1).  If  the
		     minor    version	is
		     omitted,  it  is  as‐
		     sumed  to	be 0.  The
		     operator may be sepa‐
		     rated from the string
		     version and from  the
		     version  number argu‐
		     ment by whitespace.

	      application
		     The application  con‐
		     struct is used to in‐
		     clude    application-
		     specific	 settings.
		     Each   program  using
		     the readline  library
		     sets  the application
		     name, and an initial‐
		     ization file can test
		     for   a	particular
		     value.  This could be
		     used  to bind key se‐
		     quences to	 functions
		     useful for a specific
		     program.	 For   in‐
		     stance, the following
		     command  adds  a  key
		     sequence  that quotes
		     the current or previ‐
		     ous word in bash:

		     $if Bash
		     # Quote the current or previous word
		     "\C-xq": "\eb\"\ef\""
		     $endif

	      variable
		     The   variable   con‐
		     struct  provides sim‐
		     ple  equality   tests
		     for   readline  vari‐
		     ables   and   values.
		     The permitted compar‐
		     ison operators are =,
		     ==,   and	 !=.   The
		     variable name must be
		     separated	from   the
		     comparison	  operator
		     by	 whitespace;   the
		     operator may be sepa‐
		     rated  from the value
		     on	 the  right   hand
		     side  by  whitespace.
		     Both    string    and
		     boolean variables may
		     be	  tested.  Boolean
		     variables	 must	be
		     tested   against  the
		     values on and off.

       $endif This command, as seen in the
	      previous example, terminates
	      an $if command.

       $else  Commands in this	branch	of
	      the  $if	directive are exe‐
	      cuted if the test fails.

       $include
	      This directive takes a  sin‐
	      gle  filename as an argument
	      and reads commands and bind‐
	      ings from	 that  file.   For
	      example,	the  following di‐
	      rective would read  /etc/in‐
	      putrc:

	      $include	/etc/inputrc

   Searching
       Readline	  provides   commands  for
       searching through the command  his‐
       tory  (see HISTORY below) for lines
       containing  a   specified   string.
       There  are two search modes: incre‐
       mental and non-incremental.

       Incremental searches  begin  before
       the  user  has  finished typing the
       search string.  As  each	 character
       of  the	search	string	is  typed,
       readline displays  the  next  entry
       from   the   history  matching  the
       string typed so far.  An	 incremen‐
       tal  search  requires  only as many
       characters as needed  to	 find  the
       desired history entry.  The charac‐
       ters  present  in  the value of the
       isearch-terminators  variable   are
       used  to	 terminate  an incremental
       search.	If that variable  has  not
       been  assigned  a  value the Escape
       and Control-J characters will  ter‐
       minate an incremental search.  Con‐
       trol-G  will  abort  an incremental
       search  and  restore  the  original
       line.   When  the  search is termi‐
       nated, the history entry containing
       the search string becomes the  cur‐
       rent line.

       To  find	 other matching entries in
       the history list, type Control-S or
       Control-R  as  appropriate.    This
       will  search backward or forward in
       the  history  for  the  next  entry
       matching the search string typed so
       far.   Any other key sequence bound
       to a readline command  will  termi‐
       nate  the  search  and execute that
       command.	 For instance,	a  newline
       will  terminate	the search and ac‐
       cept the	 line,	thereby	 executing
       the command from the history list.

       Readline	 remembers the last incre‐
       mental search string.  If two  Con‐
       trol-Rs	are  typed without any in‐
       tervening characters defining a new
       search	string,	  any	remembered
       search string is used.

       Non-incremental	searches  read the
       entire search string before  start‐
       ing  to search for matching history
       lines.  The search  string  may	be
       typed by the user or be part of the
       contents of the current line.

   Readline Command Names
       The  following  is  a  list  of the
       names of the commands and  the  de‐
       fault  key  sequences to which they
       are bound.  Command  names  without
       an  accompanying	 key  sequence are
       unbound by default.  In the follow‐
       ing descriptions, point	refers	to
       the  current  cursor  position, and
       mark refers to  a  cursor  position
       saved by the set-mark command.  The
       text  between the point and mark is
       referred to as the region.

   Commands for Moving
       beginning-of-line (C-a)
	      Move to  the  start  of  the
	      current line.
       end-of-line (C-e)
	      Move to the end of the line.
       forward-char (C-f)
	      Move forward a character.
       backward-char (C-b)
	      Move back a character.
       forward-word (M-f)
	      Move  forward  to the end of
	      the next	word.	Words  are
	      composed	 of   alphanumeric
	      characters (letters and dig‐
	      its).
       backward-word (M-b)
	      Move back to  the	 start	of
	      the   current   or  previous
	      word.  Words are composed of
	      alphanumeric	characters
	      (letters and digits).
       shell-forward-word
	      Move  forward  to the end of
	      the next	word.	Words  are
	      delimited	   by	non-quoted
	      shell metacharacters.
       shell-backward-word
	      Move back to  the	 start	of
	      the   current   or  previous
	      word.  Words  are	 delimited
	      by      non-quoted     shell
	      metacharacters.
       previous-screen-line
	      Attempt to move point to the
	      same physical screen  column
	      on   the	previous  physical
	      screen line. This	 will  not
	      have  the	 desired effect if
	      the  current  readline  line
	      does  not	 take up more than
	      one  physical  line  or	if
	      point  is	 not  greater than
	      the  length  of  the  prompt
	      plus the screen width.
       next-screen-line
	      Attempt to move point to the
	      same  physical screen column
	      on the next physical  screen
	      line. This will not have the
	      desired  effect  if the cur‐
	      rent readline line does  not
	      take up more than one physi‐
	      cal line or if the length of
	      the current readline line is
	      not  greater than the length
	      of  the  prompt	plus   the
	      screen width.
       clear-display (M-C-l)
	      Clear  the  screen  and,	if
	      possible,	  the	terminal's
	      scrollback  buffer, then re‐
	      draw the current line, leav‐
	      ing the current line at  the
	      top of the screen.
       clear-screen (C-l)
	      Clear  the  screen, then re‐
	      draw the current line, leav‐
	      ing the current line at  the
	      top  of the screen.  With an
	      argument, refresh	 the  cur‐
	      rent  line  without clearing
	      the screen.
       redraw-current-line
	      Refresh the current line.

   Commands for Manipulating the History
       accept-line (Newline, Return)
	      Accept the  line	regardless
	      of  where the cursor is.	If
	      this line is non-empty,  add
	      it  to  the history list ac‐
	      cording to the state of  the
	      HISTCONTROL   variable.	If
	      the line is a modified  his‐
	      tory  line, then restore the
	      history line to its original
	      state.
       previous-history (C-p)
	      Fetch the	 previous  command
	      from  the history list, mov‐
	      ing back in the list.
       next-history (C-n)
	      Fetch the next command  from
	      the   history  list,  moving
	      forward in the list.
       beginning-of-history (M-<)
	      Move to the  first  line	in
	      the history.
       end-of-history (M->)
	      Move to the end of the input
	      history, i.e., the line cur‐
	      rently being entered.
       operate-and-get-next (C-o)
	      Accept  the current line for
	      execution and fetch the next
	      line relative to the current
	      line from	 the  history  for
	      editing.	 A  numeric  argu‐
	      ment, if supplied, specifies
	      the history entry to use in‐
	      stead of the current line.
       fetch-history
	      With  a  numeric	 argument,
	      fetch  that  entry  from the
	      history list and make it the
	      current  line.   Without	an
	      argument,	 move  back to the
	      first entry in  the  history
	      list.
       reverse-search-history (C-r)
	      Search  backward starting at
	      the current line and  moving
	      `up'  through the history as
	      necessary.  This is  an  in‐
	      cremental search.
       forward-search-history (C-s)
	      Search  forward  starting at
	      the current line and  moving
	      `down'  through  the history
	      as necessary.   This  is	an
	      incremental search.
       non-incremental-reverse-search-his‐
       tory (M-p)
	      Search  backward through the
	      history starting at the cur‐
	      rent line using a non-incre‐
	      mental search for	 a  string
	      supplied by the user.
       non-incremental-forward-search-his‐
       tory (M-n)
	      Search  forward  through the
	      history using  a	non-incre‐
	      mental  search  for a string
	      supplied by the user.
       history-search-forward
	      Search forward  through  the
	      history  for  the	 string of
	      characters between the start
	      of the current line and  the
	      point.  This is a non-incre‐
	      mental search.
       history-search-backward
	      Search  backward through the
	      history for  the	string	of
	      characters between the start
	      of  the current line and the
	      point.  This is a non-incre‐
	      mental search.
       history-substring-search-backward
	      Search backward through  the
	      history  for  the	 string of
	      characters between the start
	      of the current line and  the
	      current cursor position (the
	      point).	The  search string
	      may match anywhere in a his‐
	      tory line.  This is  a  non-
	      incremental search.
       history-substring-search-forward
	      Search  forward  through the
	      history for  the	string	of
	      characters between the start
	      of  the current line and the
	      point.   The  search  string
	      may match anywhere in a his‐
	      tory  line.   This is a non-
	      incremental search.
       yank-nth-arg (M-C-y)
	      Insert the first argument to
	      the previous  command  (usu‐
	      ally  the second word on the
	      previous	line)  at   point.
	      With  an	argument n, insert
	      the nth word from the previ‐
	      ous command  (the	 words	in
	      the  previous  command begin
	      with word	 0).   A  negative
	      argument	 inserts  the  nth
	      word from	 the  end  of  the
	      previous	command.  Once the
	      argument n is computed,  the
	      argument	is extracted as if
	      the "!n"	history	 expansion
	      had been specified.
       yank-last-arg (M-., M-_)
	      Insert  the last argument to
	      the  previous  command  (the
	      last  word  of  the previous
	      history entry).  With a  nu‐
	      meric  argument,	behave ex‐
	      actly   like   yank-nth-arg.
	      Successive      calls	to
	      yank-last-arg   move    back
	      through  the  history  list,
	      inserting the last word  (or
	      the  word	 specified  by the
	      argument to the first  call)
	      of  each	line in turn.  Any
	      numeric argument supplied to
	      these successive	calls  de‐
	      termines	the  direction	to
	      move through the history.	 A
	      negative	argument  switches
	      the  direction  through  the
	      history (back  or	 forward).
	      The history expansion facil‐
	      ities  are  used	to extract
	      the last	word,  as  if  the
	      "!$"  history  expansion had
	      been specified.
       shell-expand-line (M-C-e)
	      Expand the line as the shell
	      does.  This  performs  alias
	      and   history  expansion	as
	      well as  all  of	the  shell
	      word  expansions.	  See HIS‐
	      TORY EXPANSION below  for	 a
	      description  of  history ex‐
	      pansion.
       history-expand-line (M-^)
	      Perform history expansion on
	      the current line.	 See  HIS‐
	      TORY  EXPANSION  below for a
	      description of  history  ex‐
	      pansion.
       magic-space
	      Perform history expansion on
	      the  current line and insert
	      a space.	See HISTORY EXPAN‐
	      SION below for a description
	      of history expansion.
       alias-expand-line
	      Perform alias  expansion	on
	      the   current   line.    See
	      ALIASES above for a descrip‐
	      tion of alias expansion.
       history-and-alias-expand-line
	      Perform  history	and  alias
	      expansion	  on  the  current
	      line.
       insert-last-argument (M-., M-_)
	      A synonym for yank-last-arg.
       edit-and-execute-command (C-x C-e)
	      Invoke an editor on the cur‐
	      rent command line, and  exe‐
	      cute  the	 result	 as  shell
	      commands.	 Bash attempts	to
	      invoke $VISUAL, $EDITOR, and
	      emacs as the editor, in that
	      order.

   Commands for Changing Text
       end-of-file (usually C-d)
	      The   character	indicating
	      end-of-file as set, for  ex‐
	      ample, by ``stty''.  If this
	      character is read when there
	      are  no  characters  on  the
	      line, and point  is  at  the
	      beginning of the line, read‐
	      line  interprets	it  as the
	      end  of  input  and  returns
	      EOF.
       delete-char (C-d)
	      Delete   the   character	at
	      point.  If this function	is
	      bound  to the same character
	      as the tty EOF character, as
	      C-d commonly is,	see  above
	      for the effects.
       backward-delete-char (Rubout)
	      Delete  the character behind
	      the cursor.   When  given	 a
	      numeric  argument,  save the
	      deleted  text  on	 the  kill
	      ring.
       forward-backward-delete-char
	      Delete  the  character under
	      the cursor, unless the  cur‐
	      sor  is  at  the	end of the
	      line,  in	 which	case   the
	      character	 behind the cursor
	      is deleted.
       quoted-insert (C-q, C-v)
	      Add the next character typed
	      to the line verbatim.   This
	      is  how to insert characters
	      like C-q, for example.
       tab-insert (C-v TAB)
	      Insert a tab character.
       self-insert (a, b, A, 1, !, ...)
	      Insert the character typed.
       transpose-chars (C-t)
	      Drag  the	 character  before
	      point forward over the char‐
	      acter at point, moving point
	      forward  as  well.  If point
	      is at the end of	the  line,
	      then this transposes the two
	      characters   before   point.
	      Negative arguments  have	no
	      effect.
       transpose-words (M-t)
	      Drag  the	 word before point
	      past the word  after  point,
	      moving  point over that word
	      as well.	If point is at the
	      end of the line, this trans‐
	      poses the last two words	on
	      the line.
       upcase-word (M-u)
	      Uppercase	 the  current  (or
	      following)  word.	  With	 a
	      negative argument, uppercase
	      the  previous  word,  but do
	      not move point.
       downcase-word (M-l)
	      Lowercase	 the  current  (or
	      following)   word.   With	 a
	      negative argument, lowercase
	      the previous  word,  but	do
	      not move point.
       capitalize-word (M-c)
	      Capitalize  the  current (or
	      following)  word.	  With	 a
	      negative	argument, capital‐
	      ize the previous	word,  but
	      do not move point.
       overwrite-mode
	      Toggle overwrite mode.  With
	      an explicit positive numeric
	      argument,	 switches to over‐
	      write  mode.   With  an  ex‐
	      plicit  non-positive numeric
	      argument, switches to insert
	      mode.  This command  affects
	      only  emacs  mode;  vi  mode
	      does overwrite  differently.
	      Each   call   to	readline()
	      starts in insert	mode.	In
	      overwrite	 mode,	characters
	      bound to self-insert replace
	      the  text	 at  point  rather
	      than pushing the text to the
	      right.   Characters bound to
	      backward-delete-char replace
	      the character  before  point
	      with  a  space.  By default,
	      this command is unbound.

   Killing and Yanking
       kill-line (C-k)
	      Kill the text from point	to
	      the end of the line.
       backward-kill-line (C-x Rubout)
	      Kill  backward to the begin‐
	      ning of the line.
       unix-line-discard (C-u)
	      Kill backward from point	to
	      the  beginning  of the line.
	      The killed text is saved	on
	      the kill-ring.
       kill-whole-line
	      Kill  all	 characters on the
	      current  line,   no   matter
	      where point is.
       kill-word (M-d)
	      Kill  from  point to the end
	      of the current word,  or	if
	      between words, to the end of
	      the  next word.  Word bound‐
	      aries are the same as  those
	      used by forward-word.
       backward-kill-word (M-Rubout)
	      Kill  the word behind point.
	      Word boundaries are the same
	      as  those	 used	by   back‐
	      ward-word.
       shell-kill-word
	      Kill  from  point to the end
	      of the current word,  or	if
	      between words, to the end of
	      the  next word.  Word bound‐
	      aries are the same as  those
	      used by shell-forward-word.
       shell-backward-kill-word
	      Kill  the word behind point.
	      Word boundaries are the same
	      as those used by shell-back‐
	      ward-word.
       unix-word-rubout (C-w)
	      Kill the word behind  point,
	      using  white space as a word
	      boundary.	 The  killed  text
	      is saved on the kill-ring.
       unix-filename-rubout
	      Kill  the word behind point,
	      using white  space  and  the
	      slash  character as the word
	      boundaries.  The killed text
	      is saved on the kill-ring.
       delete-horizontal-space (M-\)
	      Delete all spaces	 and  tabs
	      around point.
       kill-region
	      Kill the text in the current
	      region.
       copy-region-as-kill
	      Copy  the text in the region
	      to the kill buffer.
       copy-backward-word
	      Copy the word  before  point
	      to  the  kill  buffer.   The
	      word boundaries are the same
	      as backward-word.
       copy-forward-word
	      Copy  the	  word	 following
	      point  to	 the  kill buffer.
	      The word boundaries are  the
	      same as forward-word.
       yank (C-y)
	      Yank  the	 top  of  the kill
	      ring  into  the  buffer	at
	      point.
       yank-pop (M-y)
	      Rotate  the  kill	 ring, and
	      yank  the	 new  top.    Only
	      works   following	  yank	or
	      yank-pop.

   Numeric Arguments
       digit-argument (M-0, M-1, ..., M--)
	      Add this digit to the  argu‐
	      ment  already  accumulating,
	      or  start	 a  new	 argument.
	      M--  starts a negative argu‐
	      ment.
       universal-argument
	      This is another way to spec‐
	      ify an  argument.	  If  this
	      command  is  followed by one
	      or more  digits,	optionally
	      with  a  leading minus sign,
	      those digits define the  ar‐
	      gument.	If  the command is
	      followed by digits,  execut‐
	      ing universal-argument again
	      ends  the	 numeric argument,
	      but  is  otherwise  ignored.
	      As  a  special case, if this
	      command is immediately  fol‐
	      lowed by a character that is
	      neither  a  digit	 nor minus
	      sign, the argument count for
	      the next command	is  multi‐
	      plied by four.  The argument
	      count  is	 initially one, so
	      executing this function  the
	      first  time  makes the argu‐
	      ment count  four,	 a  second
	      time   makes   the  argument
	      count sixteen, and so on.

   Completing
       complete (TAB)
	      Attempt to  perform  comple‐
	      tion   on	 the  text  before
	      point.  Bash  attempts  com‐
	      pletion treating the text as
	      a	 variable (if the text be‐
	      gins with $),  username  (if
	      the  text	 begins	 with  ~),
	      hostname (if the text begins
	      with @), or command (includ‐
	      ing aliases  and	functions)
	      in  turn.	  If none of these
	      produces a  match,  filename
	      completion is attempted.
       possible-completions (M-?)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point.
       insert-completions (M-*)
	      Insert  all  completions	of
	      the text before  point  that
	      would have been generated by
	      possible-completions.
       menu-complete
	      Similar to complete, but re‐
	      places  the  word to be com‐
	      pleted with a  single  match
	      from  the	 list  of possible
	      completions.  Repeated  exe‐
	      cution	of   menu-complete
	      steps through  the  list	of
	      possible	 completions,  in‐
	      serting each match in  turn.
	      At  the  end  of the list of
	      completions,  the	 bell	is
	      rung (subject to the setting
	      of bell-style) and the orig‐
	      inal  text  is restored.	An
	      argument of n moves n  posi‐
	      tions forward in the list of
	      matches; a negative argument
	      may be used to move backward
	      through the list.	 This com‐
	      mand is intended to be bound
	      to  TAB,	but  is unbound by
	      default.
       menu-complete-backward
	      Identical to  menu-complete,
	      but  moves  backward through
	      the list of possible comple‐
	      tions, as	 if  menu-complete
	      had  been	 given	a negative
	      argument.	 This  command	is
	      unbound by default.
       delete-char-or-list
	      Deletes  the character under
	      the cursor if not at the be‐
	      ginning or end of	 the  line
	      (like  delete-char).   If at
	      the end of the line, behaves
	      identically to possible-com‐
	      pletions.	 This  command	is
	      unbound by default.
       complete-filename (M-/)
	      Attempt  filename completion
	      on the text before point.
       possible-filename-completions (C-x
       /)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point,  treating	it  as	 a
	      filename.
       complete-username (M-~)
	      Attempt  completion  on  the
	      text before point,  treating
	      it as a username.
       possible-username-completions (C-x
       ~)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point,   treating	 it  as	 a
	      username.
       complete-variable (M-$)
	      Attempt  completion  on  the
	      text  before point, treating
	      it as a shell variable.
       possible-variable-completions (C-x
       $)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point,  treating	it  as	 a
	      shell variable.
       complete-hostname (M-@)
	      Attempt  completion  on  the
	      text before point,  treating
	      it as a hostname.
       possible-hostname-completions (C-x
       @)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point,   treating	 it  as	 a
	      hostname.
       complete-command (M-!)
	      Attempt  completion  on  the
	      text  before point, treating
	      it as a command name.   Com‐
	      mand  completion attempts to
	      match   the   text   against
	      aliases,	 reserved   words,
	      shell    functions,    shell
	      builtins,	 and  finally exe‐
	      cutable filenames,  in  that
	      order.
       possible-command-completions (C-x
       !)
	      List  the	 possible  comple‐
	      tions  of	 the  text  before
	      point, treating it as a com‐
	      mand name.
       dynamic-complete-history (M-TAB)
	      Attempt  completion  on  the
	      text before point, comparing
	      the text against lines  from
	      the  history list for possi‐
	      ble completion matches.
       dabbrev-expand
	      Attempt menu  completion	on
	      the  text before point, com‐
	      paring  the   text   against
	      lines  from the history list
	      for   possible	completion
	      matches.
       complete-into-braces (M-{)
	      Perform  filename completion
	      and insert the list of  pos‐
	      sible  completions  enclosed
	      within braces so the list is
	      available to the shell  (see
	      Brace Expansion above).

   Keyboard Macros
       start-kbd-macro (C-x ()
	      Begin  saving the characters
	      typed into the current  key‐
	      board macro.
       end-kbd-macro (C-x ))
	      Stop  saving  the characters
	      typed into the current  key‐
	      board  macro  and	 store the
	      definition.
       call-last-kbd-macro (C-x e)
	      Re-execute the last keyboard
	      macro defined, by making the
	      characters in the macro  ap‐
	      pear as if typed at the key‐
	      board.
       print-last-kbd-macro ()
	      Print   the   last  keyboard
	      macro defined  in	 a  format
	      suitable	 for  the  inputrc
	      file.

   Miscellaneous
       re-read-init-file (C-x C-r)
	      Read in the contents of  the
	      inputrc  file,  and incorpo‐
	      rate any bindings	 or  vari‐
	      able    assignments    found
	      there.
       abort (C-g)
	      Abort  the  current  editing
	      command  and ring the termi‐
	      nal's bell (subject  to  the
	      setting of bell-style).
       do-lowercase-version (M-A, M-B,
       M-x, ...)
	      If  the metafied character x
	      is uppercase, run	 the  com‐
	      mand  that  is  bound to the
	      corresponding metafied  low‐
	      ercase  character.   The be‐
	      havior is undefined if x	is
	      already lowercase.
       prefix-meta (ESC)
	      Metafy  the  next	 character
	      typed.  ESC f is	equivalent
	      to Meta-f.
       undo (C-_, C-x C-u)
	      Incremental undo, separately
	      remembered for each line.
       revert-line (M-r)
	      Undo  all	 changes  made	to
	      this line.  This is like ex‐
	      ecuting  the  undo   command
	      enough  times  to return the
	      line to its initial state.
       tilde-expand (M-&)
	      Perform tilde  expansion	on
	      the current word.
       set-mark (C-@, M-<space>)
	      Set  the	mark to the point.
	      If  a  numeric  argument	is
	      supplied, the mark is set to
	      that position.
       exchange-point-and-mark (C-x C-x)
	      Swap   the  point	 with  the
	      mark.   The  current  cursor
	      position is set to the saved
	      position, and the old cursor
	      position	is  saved  as  the
	      mark.
       character-search (C-])
	      A	 character  is	read   and
	      point  is	 moved to the next
	      occurrence of  that  charac‐
	      ter.   A	negative  argument
	      searches for previous occur‐
	      rences.
       character-search-backward (M-C-])
	      A	 character  is	read   and
	      point is moved to the previ‐
	      ous occurrence of that char‐
	      acter.   A negative argument
	      searches for subsequent  oc‐
	      currences.
       skip-csi-sequence
	      Read  enough  characters	to
	      consume a multi-key sequence
	      such as  those  defined  for
	      keys   like  Home	 and  End.
	      Such sequences begin with	 a
	      Control  Sequence	 Indicator
	      (CSI),  usually  ESC-[.	If
	      this  sequence  is  bound to
	      "\[",  keys  producing  such
	      sequences	 will  have no ef‐
	      fect unless explicitly bound
	      to a readline  command,  in‐
	      stead   of  inserting  stray
	      characters into the  editing
	      buffer.	This is unbound by
	      default, but  usually  bound
	      to ESC-[.
       insert-comment (M-#)
	      Without  a numeric argument,
	      the value	 of  the  readline
	      comment-begin   variable	is
	      inserted at the beginning of
	      the current line.	 If a  nu‐
	      meric  argument is supplied,
	      this command acts as a  tog‐
	      gle:  if	the  characters at
	      the beginning of the line do
	      not match the value of  com‐
	      ment-begin, the value is in‐
	      serted,  otherwise the char‐
	      acters in comment-begin  are
	      deleted  from  the beginning
	      of  the  line.   In   either
	      case,  the  line is accepted
	      as if  a	newline	 had  been
	      typed.  The default value of
	      comment-begin   causes  this
	      command to make the  current
	      line  a shell comment.  If a
	      numeric argument causes  the
	      comment  character to be re‐
	      moved, the line will be exe‐
	      cuted by the shell.
       spell-correct-word (C-x s)
	      Perform spelling	correction
	      on  the current word, treat‐
	      ing it  as  a  directory	or
	      filename, in the same way as
	      the  cdspell  shell  option.
	      Word boundaries are the same
	      as those used by	shell-for‐
	      ward-word.
       glob-complete-word (M-g)
	      The  word	 before	 point	is
	      treated  as  a  pattern  for
	      pathname	expansion, with an
	      asterisk	 implicitly    ap‐
	      pended.	 This  pattern	is
	      used to generate a  list	of
	      matching	filenames for pos‐
	      sible completions.
       glob-expand-word (C-x *)
	      The  word	 before	 point	is
	      treated  as  a  pattern  for
	      pathname expansion, and  the
	      list  of	matching filenames
	      is inserted,  replacing  the
	      word.  If a numeric argument
	      is  supplied, an asterisk is
	      appended before pathname ex‐
	      pansion.
       glob-list-expansions (C-x g)
	      The list of expansions  that
	      would have been generated by
	      glob-expand-word	 is   dis‐
	      played, and the line is  re‐
	      drawn.   If  a numeric argu‐
	      ment is supplied, an  aster‐
	      isk is appended before path‐
	      name expansion.
       dump-functions
	      Print  all  of the functions
	      and their	 key  bindings	to
	      the  readline output stream.
	      If  a  numeric  argument	is
	      supplied, the output is for‐
	      matted in such a way that it
	      can be made part of an inpu‐
	      trc file.
       dump-variables
	      Print  all  of  the settable
	      readline variables and their
	      values to the readline  out‐
	      put  stream.   If	 a numeric
	      argument	is  supplied,  the
	      output  is formatted in such
	      a way that it  can  be  made
	      part of an inputrc file.
       dump-macros
	      Print  all  of  the readline
	      key   sequences	bound	to
	      macros  and the strings they
	      output.  If a numeric  argu‐
	      ment is supplied, the output
	      is  formatted  in such a way
	      that it can be made part	of
	      an inputrc file.
       display-shell-version (C-x C-v)
	      Display  version information
	      about the	 current  instance
	      of bash.

   Programmable Completion
       When  word  completion is attempted
       for an argument to  a  command  for
       which a completion specification (a
       compspec)  has  been  defined using
       the  complete  builtin  (see  SHELL
       BUILTIN	COMMANDS  below), the pro‐
       grammable completion facilities are
       invoked.

       First, the command name is  identi‐
       fied.   If  the command word is the
       empty string (completion	 attempted
       at the beginning of an empty line),
       any  compspec  defined  with the -E
       option to complete is used.   If	 a
       compspec	 has been defined for that
       command, the compspec  is  used	to
       generate	 the list of possible com‐
       pletions for the word.  If the com‐
       mand word is  a	full  pathname,	 a
       compspec	 for  the full pathname is
       searched for first.  If no compspec
       is found for the full pathname,	an
       attempt	is made to find a compspec
       for the portion following the final
       slash.  If those	 searches  do  not
       result  in a compspec, any compspec
       defined with the -D option to  com‐
       plete  is  used as the default.	If
       there is no default compspec,  bash
       attempts	 alias	expansion  on  the
       command word as a final resort, and
       attempts to find a compspec for the
       command word  from  any	successful
       expansion.

       Once  a compspec has been found, it
       is used to  generate  the  list	of
       matching	 words.	  If a compspec is
       not found, the default bash comple‐
       tion as described above under  Com‐
       pleting is performed.

       First, the actions specified by the
       compspec	 are  used.   Only matches
       which are prefixed by the word  be‐
       ing  completed  are returned.  When
       the -f or -d  option  is	 used  for
       filename	 or directory name comple‐
       tion, the shell variable FIGNORE is
       used to filter the matches.

       Any  completions	 specified  by	 a
       pathname	 expansion  pattern to the
       -G option are generated next.   The
       words generated by the pattern need
       not match the word being completed.
       The  GLOBIGNORE	shell  variable is
       not used to filter the matches, but
       the FIGNORE variable is used.

       Next, the string specified  as  the
       argument	 to  the -W option is con‐
       sidered.	 The string is first split
       using the  characters  in  the  IFS
       special	 variable  as  delimiters.
       Shell  quoting  is  honored.   Each
       word  is	 then expanded using brace
       expansion, tilde expansion, parame‐
       ter and variable expansion, command
       substitution, and arithmetic expan‐
       sion, as described above under  EX‐
       PANSION.	 The results are split us‐
       ing the rules described above under
       Word Splitting.	The results of the
       expansion     are    prefix-matched
       against the word	 being	completed,
       and  the	 matching words become the
       possible completions.

       After these matches have been  gen‐
       erated,	any shell function or com‐
       mand specified with the -F  and	-C
       options	is invoked.  When the com‐
       mand or function	 is  invoked,  the
       COMP_LINE,   COMP_POINT,	 COMP_KEY,
       and  COMP_TYPE  variables  are  as‐
       signed  values  as  described above
       under Shell Variables.  If a  shell
       function	  is  being  invoked,  the
       COMP_WORDS and COMP_CWORD variables
       are also set.  When the function or
       command is invoked, the first argu‐
       ment ($1) is the name of	 the  com‐
       mand whose arguments are being com‐
       pleted, the second argument ($2) is
       the  word  being completed, and the
       third argument  ($3)  is	 the  word
       preceding  the word being completed
       on the current  command	line.	No
       filtering  of the generated comple‐
       tions against the word  being  com‐
       pleted  is  performed; the function
       or command has complete freedom	in
       generating the matches.

       Any  function  specified with -F is
       invoked first.	The  function  may
       use  any	 of  the shell facilities,
       including the compgen  builtin  de‐
       scribed	 below,	 to  generate  the
       matches.	 It must put the  possible
       completions  in the COMPREPLY array
       variable, one per array element.

       Next, any  command  specified  with
       the  -C option is invoked in an en‐
       vironment  equivalent  to   command
       substitution.   It  should  print a
       list of completions, one per  line,
       to  the standard output.	 Backslash
       may be used to escape a newline, if
       necessary.

       After all of the	 possible  comple‐
       tions  are  generated,  any  filter
       specified with the -X option is ap‐
       plied to the list.  The filter is a
       pattern as used for pathname expan‐
       sion; a & in  the  pattern  is  re‐
       placed  with  the  text of the word
       being completed.	 A literal  &  may
       be  escaped  with  a backslash; the
       backslash  is  removed  before  at‐
       tempting	 a  match.  Any completion
       that matches the	 pattern  will	be
       removed from the list.  A leading !
       negates	the  pattern; in this case
       any  completion	not  matching  the
       pattern	will  be  removed.  If the
       nocasematch  shell  option  is  en‐
       abled, the match is performed with‐
       out  regard  to	the case of alpha‐
       betic characters.

       Finally,	 any  prefix  and   suffix
       specified  with	the  -P and -S op‐
       tions are added to each	member	of
       the completion list, and the result
       is returned to the readline comple‐
       tion  code  as the list of possible
       completions.

       If the  previously-applied  actions
       do  not	generate  any matches, and
       the -o dirnames option was supplied
       to complete when the  compspec  was
       defined,	 directory name completion
       is attempted.

       If the -o plusdirs option was  sup‐
       plied to complete when the compspec
       was defined, directory name comple‐
       tion  is	 attempted and any matches
       are added to  the  results  of  the
       other actions.

       By default, if a compspec is found,
       whatever	 it  generates is returned
       to the completion code as the  full
       set  of	possible completions.  The
       default bash  completions  are  not
       attempted, and the readline default
       of filename completion is disabled.
       If  the	-o  bashdefault option was
       supplied to complete when the comp‐
       spec was defined, the bash  default
       completions  are	 attempted  if the
       compspec generates no matches.	If
       the  -o default option was supplied
       to complete when the  compspec  was
       defined, readline's default comple‐
       tion will be performed if the comp‐
       spec  (and,  if	attempted, the de‐
       fault bash completions) generate no
       matches.

       When a compspec indicates that  di‐
       rectory name completion is desired,
       the  programmable  completion func‐
       tions force readline  to	 append	 a
       slash  to completed names which are
       symbolic links to directories, sub‐
       ject to the value of  the  mark-di‐
       rectories  readline  variable,  re‐
       gardless	 of  the  setting  of  the
       mark-symlinked-directories readline
       variable.

       There  is  some support for dynami‐
       cally modifying completions.   This
       is  most useful when used in combi‐
       nation with  a  default	completion
       specified  with	complete -D.  It's
       possible for shell  functions  exe‐
       cuted as completion handlers to in‐
       dicate  that  completion	 should be
       retried by returning an exit status
       of 124.	If a  shell  function  re‐
       turns 124, and changes the compspec
       associated   with  the  command	on
       which completion is being attempted
       (supplied  as  the  first  argument
       when  the  function  is	executed),
       programmable  completion	  restarts
       from the beginning, with an attempt
       to  find	 a  new	 compspec for that
       command.	 This allows a set of com‐
       pletions to be built dynamically as
       completion  is  attempted,   rather
       than being loaded all at once.

       For  instance,  assuming that there
       is a  library  of  compspecs,  each
       kept in a file corresponding to the
       name  of the command, the following
       default completion  function  would
       load completions dynamically:

       _completion_loader()
       {
	    .		"/etc/bash_comple‐
       tion.d/$1.sh"  >/dev/null  2>&1	&&
       return 124
       }
       complete	 -D  -F _completion_loader
       -o bashdefault -o default

HISTORY
       When the -o history option  to  the
       set  builtin  is enabled, the shell
       provides access to the command his‐
       tory, the list of  commands  previ‐
       ously  typed.   The  value  of  the
       HISTSIZE variable is  used  as  the
       number  of  commands  to	 save in a
       history list.  The text of the last
       HISTSIZE commands (default 500)	is
       saved.	The shell stores each com‐
       mand in the history list	 prior	to
       parameter  and  variable	 expansion
       (see  EXPANSION	above)	but  after
       history	 expansion  is	performed,
       subject to the values of the  shell
       variables  HISTIGNORE  and HISTCON‐
       TROL.

       On startup, the history is initial‐
       ized from the  file  named  by  the
       variable	     HISTFILE	  (default
       ~/.bash_history).  The  file  named
       by  the	value of HISTFILE is trun‐
       cated, if necessary, to contain	no
       more than the number of lines spec‐
       ified by the value of HISTFILESIZE.
       If HISTFILESIZE is unset, or set to
       null, a non-numeric value, or a nu‐
       meric  value  less  than	 zero, the
       history	file  is  not	truncated.
       When  the  history  file	 is  read,
       lines beginning	with  the  history
       comment	character followed immedi‐
       ately by a digit are interpreted as
       timestamps for the  following  his‐
       tory  line.   These  timestamps are
       optionally displayed  depending	on
       the  value  of  the  HISTTIMEFORMAT
       variable.  When a shell	with  his‐
       tory enabled exits, the last $HIST‐
       SIZE lines are copied from the his‐
       tory  list  to  $HISTFILE.   If the
       histappend shell option is  enabled
       (see the description of shopt under
       SHELL  BUILTIN COMMANDS below), the
       lines are appended to  the  history
       file, otherwise the history file is
       overwritten.  If HISTFILE is unset,
       or  if  the  history  file  is  un‐
       writable, the history is not saved.
       If the HISTTIMEFORMAT  variable	is
       set, time stamps are written to the
       history	file, marked with the his‐
       tory comment character, so they may
       be preserved across shell sessions.
       This uses the history comment char‐
       acter  to  distinguish	timestamps
       from  other  history  lines.  After
       saving  the  history,  the  history
       file  is	 truncated  to	contain no
       more than HISTFILESIZE  lines.	If
       HISTFILESIZE  is	 unset,	 or set to
       null, a non-numeric value, or a nu‐
       meric value  less  than	zero,  the
       history file is not truncated.

       The  builtin  command fc (see SHELL
       BUILTIN COMMANDS below) may be used
       to list or edit	and  re-execute	 a
       portion	of  the history list.  The
       history builtin may be used to dis‐
       play or modify the history list and
       manipulate the history file.   When
       using  command-line editing, search
       commands	 are  available	 in   each
       editing mode that provide access to
       the history list.

       The shell allows control over which
       commands	 are  saved on the history
       list.  The HISTCONTROL and  HISTIG‐
       NORE  variables may be set to cause
       the shell to save only a subset	of
       the  commands entered.  The cmdhist
       shell option,  if  enabled,  causes
       the  shell  to attempt to save each
       line of a multi-line command in the
       same history  entry,  adding  semi‐
       colons  where necessary to preserve
       syntactic correctness.  The lithist
       shell option causes  the	 shell	to
       save the command with embedded new‐
       lines  instead  of semicolons.  See
       the  description	  of   the   shopt
       builtin	below  under SHELL BUILTIN
       COMMANDS for information on setting
       and unsetting shell options.

HISTORY EXPANSION
       The shell supports a history expan‐
       sion feature that is similar to the
       history	expansion  in  csh.   This
       section	describes what syntax fea‐
       tures are available.  This  feature
       is  enabled by default for interac‐
       tive shells, and	 can  be  disabled
       using  the  +H  option  to  the set
       builtin command (see SHELL  BUILTIN
       COMMANDS	 below).   Non-interactive
       shells do not perform  history  ex‐
       pansion by default.

       History	expansions introduce words
       from the history list into the  in‐
       put  stream,  making it easy to re‐
       peat commands, insert the arguments
       to a previous command into the cur‐
       rent input line, or fix	errors	in
       previous commands quickly.

       History	expansion is performed im‐
       mediately after a complete line	is
       read,  before  the  shell breaks it
       into words,  and	 is  performed	on
       each line individually without tak‐
       ing  quoting on previous lines into
       account.	 It  takes  place  in  two
       parts.	The  first is to determine
       which line from the history list to
       use during substitution.	 The  sec‐
       ond  is	to select portions of that
       line for inclusion into the current
       one.  The line  selected	 from  the
       history	is the event, and the por‐
       tions of that line that	are  acted
       upon  are words.	 Various modifiers
       are available to manipulate the se‐
       lected words.  The line	is  broken
       into  words  in the same fashion as
       when reading input, so that several
       metacharacter-separated words  sur‐
       rounded	by  quotes  are considered
       one word.  History  expansions  are
       introduced by the appearance of the
       history	expansion character, which
       is ! by	default.   Only	 backslash
       (\) and single quotes can quote the
       history	expansion  character,  but
       the history expansion character	is
       also  treated as quoted if it imme‐
       diately precedes the closing double
       quote in a double-quoted string.

       Several characters inhibit  history
       expansion if found immediately fol‐
       lowing  the history expansion char‐
       acter,  even  if	 it  is	 unquoted:
       space,  tab,  newline, carriage re‐
       turn, and =.  If the extglob  shell
       option  is enabled, ( will also in‐
       hibit expansion.

       Several shell options settable with
       the shopt builtin may  be  used	to
       tailor  the behavior of history ex‐
       pansion.	 If the	 histverify  shell
       option is enabled (see the descrip‐
       tion  of	 the shopt builtin below),
       and readline is being used, history
       substitutions are  not  immediately
       passed  to  the	shell parser.  In‐
       stead, the  expanded  line  is  re‐
       loaded  into  the  readline editing
       buffer  for  further  modification.
       If  readline is being used, and the
       histreedit shell option is enabled,
       a failed history substitution  will
       be reloaded into the readline edit‐
       ing  buffer for correction.  The -p
       option to the history builtin  com‐
       mand may be used to see what a his‐
       tory expansion will do before using
       it.   The  -s option to the history
       builtin may be used to add commands
       to the  end  of	the  history  list
       without actually executing them, so
       that  they are available for subse‐
       quent recall.

       The shell  allows  control  of  the
       various characters used by the his‐
       tory  expansion	mechanism (see the
       description of histchars above  un‐
       der  Shell  Variables).	 The shell
       uses the history comment	 character
       to  mark	 history  timestamps  when
       writing the history file.

   Event Designators
       An event designator is a	 reference
       to a command line entry in the his‐
       tory list.  Unless the reference is
       absolute,  events  are  relative to
       the current position in the history
       list.

       !      Start  a	history	 substitu‐
	      tion,  except  when followed
	      by a  blank,  newline,  car‐
	      riage  return,  = or ( (when
	      the extglob shell option	is
	      enabled	using	the  shopt
	      builtin).
       !n     Refer to command line n.
       !-n    Refer to the current command
	      minus n.
       !!     Refer to the  previous  com‐
	      mand.  This is a synonym for
	      `!-1'.
       !string
	      Refer  to	 the  most  recent
	      command preceding	 the  cur‐
	      rent position in the history
	      list starting with string.
       !?string[?]
	      Refer  to	 the  most  recent
	      command preceding	 the  cur‐
	      rent position in the history
	      list containing string.  The
	      trailing ? may be omitted if
	      string  is  followed immedi‐
	      ately  by	 a  newline.	If
	      string   is   missing,   the
	      string from the most  recent
	      search is used; it is an er‐
	      ror  if there is no previous
	      search string.
       ^string1^string2^
	      Quick substitution.   Repeat
	      the  previous  command,  re‐
	      placing	  string1     with
	      string2.	   Equivalent	to
	      ``!!:s^string1^string2^''
	      (see Modifiers below).
       !#     The  entire   command   line
	      typed so far.

   Word Designators
       Word designators are used to select
       desired	words from the event.  A :
       separates the  event  specification
       from  the  word designator.  It may
       be omitted if the  word	designator
       begins  with  a	^,  $, *, -, or %.
       Words are numbered from the  begin‐
       ning  of	 the  line, with the first
       word being  denoted  by	0  (zero).
       Words are inserted into the current
       line separated by single spaces.

       0 (zero)
	      The  zeroth  word.   For the
	      shell, this is  the  command
	      word.
       n      The nth word.
       ^      The  first  argument.   That
	      is, word 1.
       $      The last word.  This is usu‐
	      ally the last argument,  but
	      will  expand  to	the zeroth
	      word if there  is	 only  one
	      word in the line.
       %      The  first  word	matched by
	      the most	recent	`?string?'
	      search, if the search string
	      begins with a character that
	      is part of a word.
       x-y    A	 range	of words; `-y' ab‐
	      breviates `0-y'.
       *      All of the words but the ze‐
	      roth.  This is a synonym for
	      `1-$'.  It is not	 an  error
	      to  use  *  if there is just
	      one word in the  event;  the
	      empty  string is returned in
	      that case.
       x*     Abbreviates x-$.
       x-     Abbreviates x-$ like x*, but
	      omits the last word.   If	 x
	      is  missing,  it defaults to
	      0.

       If a word  designator  is  supplied
       without an event specification, the
       previous	 command  is  used  as the
       event.

   Modifiers
       After the optional word designator,
       there may appear a sequence of  one
       or more of the following modifiers,
       each preceded by a `:'.	These mod‐
       ify, or edit, the word or words se‐
       lected from the history event.

       h      Remove  a	 trailing filename
	      component, leaving only  the
	      head.
       t      Remove  all leading filename
	      components,   leaving    the
	      tail.
       r      Remove  a trailing suffix of
	      the form .xxx,  leaving  the
	      basename.
       e      Remove  all but the trailing
	      suffix.
       p      Print the new command but do
	      not execute it.
       q      Quote the substituted words,
	      escaping	further	 substitu‐
	      tions.
       x      Quote  the substituted words
	      as with q,  but  break  into
	      words  at	 blanks	 and  new‐
	      lines.  The q  and  x  modi‐
	      fiers  are  mutually  exclu‐
	      sive; the last one  supplied
	      is used.
       s/old/new/
	      Substitute new for the first
	      occurrence  of  old  in  the
	      event line.   Any	 character
	      may be used as the delimiter
	      in  place	 of  /.	 The final
	      delimiter is optional if	it
	      is the last character of the
	      event  line.   The delimiter
	      may be quoted in old and new
	      with a single backslash.	If
	      & appears in new, it is  re‐
	      placed  by  old.	 A  single
	      backslash will quote the	&.
	      If old is null, it is set to
	      the  last	 old  substituted,
	      or, if no	 previous  history
	      substitutions   took  place,
	      the   last   string   in	 a
	      !?string[?]  search.  If new
	      is  null,	 each matching old
	      is deleted.
       &      Repeat the previous  substi‐
	      tution.
       g      Cause  changes to be applied
	      over the entire event  line.
	      This  is used in conjunction
	      with	 `:s'	    (e.g.,
	      `:gs/old/new/') or `:&'.	If
	      used  with  `:s', any delim‐
	      iter can be used in place of
	      /, and the  final	 delimiter
	      is  optional  if	it  is the
	      last character of the  event
	      line.  An a may be used as a
	      synonym for g.
       G      Apply  the  following `s' or
	      `&' modifier  once  to  each
	      word in the event line.

SHELL BUILTIN COMMANDS
       Unless	 otherwise   noted,   each
       builtin command documented in  this
       section	as  accepting options pre‐
       ceded by - accepts  --  to  signify
       the  end	 of  the  options.  The :,
       true, false, and test/[ builtins do
       not accept options and do not treat
       -- specially.   The  exit,  logout,
       return,	break,	continue, let, and
       shift builtins accept  and  process
       arguments  beginning with - without
       requiring --.  Other builtins  that
       accept arguments but are not speci‐
       fied as accepting options interpret
       arguments  beginning  with - as in‐
       valid options  and  require  --	to
       prevent this interpretation.
       : [arguments]
	      No  effect; the command does
	      nothing beyond expanding ar‐
	      guments and  performing  any
	      specified redirections.  The
	      return status is zero.

	.  filename [arguments]
       source filename [arguments]
	      Read  and	 execute  commands
	      from filename in the current
	      shell environment and return
	      the exit status of the  last
	      command  executed from file‐
	      name.  If filename does  not
	      contain  a  slash, filenames
	      in PATH are used to find the
	      directory	 containing  file‐
	      name,  but filename does not
	      need to be executable.   The
	      file  searched  for  in PATH
	      need  not	  be   executable.
	      When  bash  is  not in posix
	      mode, it searches	 the  cur‐
	      rent directory if no file is
	      found in PATH.  If the sour‐
	      cepath  option  to the shopt
	      builtin  command	is  turned
	      off,   the   PATH	  is   not
	      searched.	 If any	 arguments
	      are  supplied,  they  become
	      the  positional	parameters
	      when  filename  is executed.
	      Otherwise the positional pa‐
	      rameters are unchanged.	If
	      the  -T option is enabled, .
	      inherits any trap on  DEBUG;
	      if it is not, any DEBUG trap
	      string is saved and restored
	      around  the call to ., and .
	      unsets the DEBUG trap  while
	      it  executes.   If -T is not
	      set, and	the  sourced  file
	      changes  the DEBUG trap, the
	      new value is retained when .
	      completes.  The return  sta‐
	      tus  is  the  status  of the
	      last command  exited  within
	      the script (0 if no commands
	      are  executed), and false if
	      filename	is  not	 found	or
	      cannot be read.

       alias [-p] [name[=value] ...]
	      Alias  with  no arguments or
	      with the	-p  option  prints
	      the  list	 of aliases in the
	      form  alias  name=value	on
	      standard output.	When argu‐
	      ments are supplied, an alias
	      is  defined  for	each  name
	      whose  value  is	given.	 A
	      trailing	 space	 in  value
	      causes the next word  to	be
	      checked  for alias substitu‐
	      tion when the alias  is  ex‐
	      panded.	For  each  name in
	      the argument list for  which
	      no  value	 is  supplied, the
	      name and value of the  alias
	      is  printed.   Alias returns
	      true unless a name is  given
	      for  which no alias has been
	      defined.

       bg [jobspec ...]
	      Resume  each  suspended  job
	      jobspec  in  the background,
	      as if it	had  been  started
	      with  &.	 If jobspec is not
	      present, the shell's  notion
	      of  the current job is used.
	      bg jobspec returns 0  unless
	      run when job control is dis‐
	      abled  or, when run with job
	      control enabled, any  speci‐
	      fied  jobspec  was not found
	      or was started  without  job
	      control.

       bind [-m keymap] [-lpsvPSVX]
       bind [-m keymap] [-q function] [-u
       function] [-r keyseq]
       bind [-m keymap] -f filename
       bind [-m keymap] -x key‐
       seq:shell-command
       bind [-m keymap] keyseq:func‐
       tion-name
       bind [-m keymap] keyseq:read‐
       line-command
       bind readline-command-line
	      Display current readline key
	      and  function bindings, bind
	      a key sequence to a readline
	      function or macro, or set	 a
	      readline	 variable.    Each
	      non-option  argument  is	 a
	      command  as  it would appear
	      in a readline initialization
	      file such as  .inputrc,  but
	      each binding or command must
	      be  passed as a separate ar‐
	      gument;  e.g.,  '"\C-x\C-r":
	      re-read-init-file'.      Op‐
	      tions, if supplied, have the
	      following meanings:
	      -m keymap
		     Use  keymap  as   the
		     keymap to be affected
		     by	  the	subsequent
		     bindings.	Acceptable
		     keymap   names    are
		     emacs,    emacs-stan‐
		     dard,     emacs-meta,
		     emacs-ctlx,       vi,
		     vi-move,  vi-command,
		     and vi-insert.  vi is
		     equivalent to vi-com‐
		     mand (vi-move is also
		     a	synonym); emacs is
		     equivalent		to
		     emacs-standard.
	      -l     List the names of all
		     readline functions.
	      -p     Display	  readline
		     function  names   and
		     bindings  in  such	 a
		     way that they can	be
		     re-read.
	      -P     List current readline
		     function	names  and
		     bindings.
	      -s     Display readline  key
		     sequences	 bound	to
		     macros    and     the
		     strings  they  output
		     in such  a	 way  that
		     they can be re-read.
	      -S     Display  readline key
		     sequences	bound	to
		     macros	and    the
		     strings they output.
	      -v     Display	  readline
		     variable	names  and
		     values in such a  way
		     that  they can be re-
		     read.
	      -V     List current readline
		     variable  names   and
		     values.
	      -f filename
		     Read   key	  bindings
		     from filename.
	      -q function
		     Query   about   which
		     keys invoke the named
		     function.
	      -u function
		     Unbind all keys bound
		     to	 the  named  func‐
		     tion.
	      -r keyseq
		     Remove  any   current
		     binding for keyseq.
	      -x keyseq:shell-command
		     Cause   shell-command
		     to be executed  when‐
		     ever  keyseq  is  en‐
		     tered.	      When
		     shell-command is exe‐
		     cuted, the shell sets
		     the     READLINE_LINE
		     variable to the  con‐
		     tents of the readline
		     line  buffer  and the
		     READLINE_POINT    and
		     READLINE_MARK   vari‐
		     ables to the  current
		     location  of  the in‐
		     sertion point and the
		     saved insertion point
		     (the  mark),  respec‐
		     tively.	The  shell
		     assigns  any  numeric
		     argument	the   user
		     supplied to the READ‐
		     LINE_ARGUMENT   vari‐
		     able.   If	 there was
		     no	  argument,   that
		     variable  is not set.
		     If the executed  com‐
		     mand    changes   the
		     value of any of READ‐
		     LINE_LINE,	     READ‐
		     LINE_POINT,  or READ‐
		     LINE_MARK, those  new
		     values  will  be  re‐
		     flected in the  edit‐
		     ing state.
	      -X     List   all	  key  se‐
		     quences   bound	to
		     shell   commands  and
		     the  associated  com‐
		     mands   in	 a  format
		     that can be reused as
		     input.

	      The return value is 0 unless
	      an  unrecognized	option	is
	      given or an error occurred.

       break [n]
	      Exit   from  within  a  for,
	      while,  until,   or   select
	      loop.   If  n  is specified,
	      break n levels.  n must be ≥
	      1.  If n is greater than the
	      number of	 enclosing  loops,
	      all  enclosing loops are ex‐
	      ited.  The return value is 0
	      unless n is not greater than
	      or equal to 1.

       builtin shell-builtin [arguments]
	      Execute the specified  shell
	      builtin,	passing	 it  argu‐
	      ments, and return	 its  exit
	      status.  This is useful when
	      defining	a  function  whose
	      name is the same as a  shell
	      builtin, retaining the func‐
	      tionality	  of  the  builtin
	      within the function.  The cd
	      builtin  is  commonly  rede‐
	      fined  this way.	The return
	      status	is    false	if
	      shell-builtin is not a shell
	      builtin command.

       caller [expr]
	      Returns  the  context of any
	      active  subroutine  call	(a
	      shell  function  or a script
	      executed	with  the   .	or
	      source  builtins).   Without
	      expr,  caller  displays  the
	      line number and source file‐
	      name  of the current subrou‐
	      tine call.  If  a	 non-nega‐
	      tive  integer is supplied as
	      expr,  caller  displays  the
	      line    number,	subroutine
	      name, and source file corre‐
	      sponding to that position in
	      the current  execution  call
	      stack.   This extra informa‐
	      tion may be used, for  exam‐
	      ple, to print a stack trace.
	      The  current  frame is frame
	      0.  The return  value  is	 0
	      unless the shell is not exe‐
	      cuting  a subroutine call or
	      expr does not correspond	to
	      a valid position in the call
	      stack.

       cd [-L|[-P [-e]] [-@]] [dir]
	      Change the current directory
	      to  dir.	if dir is not sup‐
	      plied, the value of the HOME
	      shell variable  is  the  de‐
	      fault.   The variable CDPATH
	      defines the search path  for
	      the   directory	containing
	      dir: each directory name	in
	      CDPATH  is searched for dir.
	      Alternative directory  names
	      in CDPATH are separated by a
	      colon (:).  A null directory
	      name  in	CDPATH is the same
	      as  the  current	directory,
	      i.e.,  ``.''.  If dir begins
	      with a slash (/),	 then  CD‐
	      PATH  is	not  used.  The -P
	      option causes cd to use  the
	      physical directory structure
	      by  resolving symbolic links
	      while traversing dir and be‐
	      fore processing instances of
	      .. in dir (see also  the	-P
	      option  to  the  set builtin
	      command);	 the   -L   option
	      forces  symbolic links to be
	      followed	by  resolving  the
	      link  after  processing  in‐
	      stances of .. in dir.  If ..
	      appears  in   dir,   it	is
	      processed	 by  removing  the
	      immediately  previous  path‐
	      name   component	from  dir,
	      back to a slash or  the  be‐
	      ginning  of  dir.	 If the -e
	      option is supplied with  -P,
	      and  the current working di‐
	      rectory cannot  be  success‐
	      fully   determined  after	 a
	      successful directory change,
	      cd will return an unsuccess‐
	      ful status.  On systems that
	      support it,  the	-@  option
	      presents	the  extended  at‐
	      tributes associated  with	 a
	      file as a directory.  An ar‐
	      gument  of - is converted to
	      $OLDPWD before the directory
	      change is attempted.   If	 a
	      non-empty	  directory   name
	      from CDPATH is used, or if -
	      is the first  argument,  and
	      the directory change is suc‐
	      cessful,	the absolute path‐
	      name of the new working  di‐
	      rectory  is  written  to the
	      standard output.	If the di‐
	      rectory change  is  success‐
	      ful,  cd	sets  the value of
	      the PWD environment variable
	      to the new  directory  name,
	      and sets the OLDPWD environ‐
	      ment  variable  to the value
	      of the current  working  di‐
	      rectory  before  the change.
	      The return value is true	if
	      the  directory  was success‐
	      fully changed; false  other‐
	      wise.

       command [-pVv] command [arg ...]
	      Run  command  with args sup‐
	      pressing	the  normal  shell
	      function	  lookup.     Only
	      builtin commands or commands
	      found in the PATH	 are  exe‐
	      cuted.   If the -p option is
	      given, the search	 for  com‐
	      mand  is	performed  using a
	      default value for PATH  that
	      is guaranteed to find all of
	      the  standard utilities.	If
	      either the -V or	-v  option
	      is  supplied,  a description
	      of command is printed.   The
	      -v  option  causes  a single
	      word indicating the  command
	      or  filename  used to invoke
	      command to be displayed; the
	      -V option	 produces  a  more
	      verbose description.  If the
	      -V or -v option is supplied,
	      the exit status is 0 if com‐
	      mand  was	 found,	 and  1 if
	      not.  If neither	option	is
	      supplied	and  an	 error oc‐
	      curred or command cannot	be
	      found,  the  exit	 status is
	      127.   Otherwise,	 the  exit
	      status	of   the   command
	      builtin is the  exit  status
	      of command.

       compgen [option] [word]
	      Generate possible completion
	      matches  for  word according
	      to the options, which may be
	      any option accepted  by  the
	      complete	builtin	 with  the
	      exception of -p and -r,  and
	      write  the  matches  to  the
	      standard output.	When using
	      the -F or	 -C  options,  the
	      various  shell variables set
	      by the programmable  comple‐
	      tion    facilities,    while
	      available,  will	not   have
	      useful values.

	      The  matches  will be gener‐
	      ated in the same way  as	if
	      the  programmable completion
	      code had generated them  di‐
	      rectly   from  a	completion
	      specification with the  same
	      flags.   If  word	 is speci‐
	      fied, only those completions
	      matching word will  be  dis‐
	      played.

	      The return value is true un‐
	      less  an	invalid	 option is
	      supplied, or no matches were
	      generated.

       complete [-abcdefgjksuv] [-o comp-
       option] [-DEI] [-A action] [-G
       globpat] [-W wordlist]
	      [-F function]  [-C  command]
	      [-X  filterpat]  [-P prefix]
	      [-S suffix] name [name ...]
       complete -pr [-DEI] [name ...]
	      Specify  how  arguments	to
	      each  name  should  be  com‐
	      pleted.  If the -p option is
	      supplied, or if  no  options
	      are  supplied, existing com‐
	      pletion  specifications  are
	      printed in a way that allows
	      them  to be reused as input.
	      The -r option removes a com‐
	      pletion  specification   for
	      each  name,  or, if no names
	      are supplied, all completion
	      specifications.  The -D  op‐
	      tion  indicates  that  other
	      supplied options and actions
	      should apply  to	the  ``de‐
	      fault''  command completion;
	      that  is,	  completion   at‐
	      tempted  on  a  command  for
	      which no completion has pre‐
	      viously been  defined.   The
	      -E   option  indicates  that
	      other supplied  options  and
	      actions	should	 apply	to
	      ``empty''	 command   comple‐
	      tion;  that  is,	completion
	      attempted on a  blank  line.
	      The -I option indicates that
	      other  supplied  options and
	      actions should apply to com‐
	      pletion on the initial  non-
	      assignment word on the line,
	      or after a command delimiter
	      such  as	;  or  |, which is
	      usually command name comple‐
	      tion.  If	 multiple  options
	      are  supplied, the -D option
	      takes  precedence	 over  -E,
	      and   both  take	precedence
	      over -I.	If any of -D,  -E,
	      or   -I  are  supplied,  any
	      other name arguments are ig‐
	      nored;   these   completions
	      only apply to the case spec‐
	      ified by the option.

	      The   process   of  applying
	      these completion	specifica‐
	      tions  when  word completion
	      is  attempted  is	 described
	      above   under   Programmable
	      Completion.

	      Other options, if specified,
	      have the following meanings.
	      The arguments to the -G, -W,
	      and -X options (and, if nec‐
	      essary, the -P  and  -S  op‐
	      tions)  should  be quoted to
	      protect them from	 expansion
	      before  the complete builtin
	      is invoked.
	      -o comp-option
		      The comp-option con‐
		      trols  several   as‐
		      pects  of	 the comp‐
		      spec's behavior  be‐
		      yond the simple gen‐
		      eration  of  comple‐
		      tions.   comp-option
		      may be one of:
		      bashdefault
			      Perform  the
			      rest of  the
			      default bash
			      completions
			      if the comp‐
			      spec  gener‐
			      ates	no
			      matches.
		      default Use    read‐
			      line's   de‐
			      fault  file‐
			      name comple‐
			      tion if  the
			      compspec
			      generates no
			      matches.
		      dirnames
			      Perform  di‐
			      rectory name
			      completion
			      if the comp‐
			      spec  gener‐
			      ates	no
			      matches.
		      filenames
			      Tell   read‐
			      line    that
			      the compspec
			      generates
			      filenames,
			      so  it   can
			      perform  any
			      file‐
			      name-spe‐
			      cific   pro‐
			      cessing
			      (like adding
			      a	 slash	to
			      directory
			      names, quot‐
			      ing  special
			      characters,
			      or suppress‐
			      ing trailing
			      spaces).
			      Intended	to
			      be used with
			      shell  func‐
			      tions.
		      noquote Tell   read‐
			      line not	to
			      quote    the
			      completed
			      words	if
			      they     are
			      filenames
			      (quoting
			      filenames is
			      the      de‐
			      fault).
		      nosort  Tell   read‐
			      line not	to
			      sort     the
			      list of pos‐
			      sible   com‐
			      pletions al‐
			      phabeti‐
			      cally.
		      nospace Tell   read‐
			      line not	to
			      append	 a
			      space   (the
			      default)	to
			      words   com‐
			      pleted	at
			      the  end	of
			      the line.
		      plusdirs
			      After    any
			      matches  de‐
			      fined by the
			      compspec are
			      generated,
			      directory
			      name comple‐
			      tion  is at‐
			      tempted  and
			      any  matches
			      are added to
			      the  results
			      of the other
			      actions.
	      -A action
		      The  action  may	be
		      one of the following
		      to generate  a  list
		      of  possible comple‐
		      tions:
		      alias   Alias names.
			      May also	be
			      specified as
			      -a.
		      arrayvar
			      Array  vari‐
			      able names.
		      binding Readline key
			      binding
			      names.
		      builtin Names	of
			      shell
			      builtin com‐
			      mands.   May
			      also	be
			      specified as
			      -b.
		      command Command
			      names.   May
			      also	be
			      specified as
			      -c.
		      directory
			      Directory
			      names.   May
			      also	be
			      specified as
			      -d.
		      disabled
			      Names	of
			      disabled
			      shell
			      builtins.
		      enabled Names of en‐
			      abled  shell
			      builtins.
		      export  Names of ex‐
			      ported shell
			      variables.
			      May  also be
			      specified as
			      -e.
		      file    File  names.
			      May  also be
			      specified as
			      -f.
		      function
			      Names	of
			      shell  func‐
			      tions.
		      group   Group names.
			      May also	be
			      specified as
			      -g.
		      helptopic
			      Help  topics
			      as  accepted
			      by  the help
			      builtin.
		      hostname
			      Hostnames,
			      as     taken
			      from     the
			      file  speci‐
			      fied  by the
			      HOSTFILE
			      shell  vari‐
			      able.
		      job     Job   names,
			      if job  con‐
			      trol  is ac‐
			      tive.    May
			      also	be
			      specified as
			      -j.
		      keyword Shell    re‐
			      served
			      words.   May
			      also	be
			      specified as
			      -k.
		      running Names	of
			      running
			      jobs, if job
			      control	is
			      active.
		      service Service
			      names.   May
			      also	be
			      specified as
			      -s.
		      setopt  Valid  argu‐
			      ments    for
			      the  -o  op‐
			      tion to  the
			      set builtin.
		      shopt   Shell option
			      names as ac‐
			      cepted	by
			      the    shopt
			      builtin.
		      signal  Signal
			      names.
		      stopped Names	of
			      stopped
			      jobs, if job
			      control	is
			      active.
		      user    User  names.
			      May also	be
			      specified as
			      -u.
		      variable
			      Names of all
			      shell  vari‐
			      ables.   May
			      also	be
			      specified as
			      -v.
	      -C command
		      command is  executed
		      in  a subshell envi‐
		      ronment,	 and   its
		      output  is  used	as
		      the possible comple‐
		      tions.	 Arguments
		      are  passed  as with
		      the -F option.
	      -F function
		      The  shell  function
		      function is executed
		      in the current shell
		      environment.    When
		      the function is exe‐
		      cuted, the first ar‐
		      gument ($1)  is  the
		      name  of the command
		      whose arguments  are
		      being completed, the
		      second argument ($2)
		      is  the  word  being
		      completed,  and  the
		      third  argument ($3)
		      is the word  preced‐
		      ing  the	word being
		      completed	  on   the
		      current	   command
		      line.  When it  fin‐
		      ishes,  the possible
		      completions are  re‐
		      trieved	from   the
		      value of the COMPRE‐
		      PLY array variable.
	      -G globpat
		      The pathname  expan‐
		      sion pattern globpat
		      is  expanded to gen‐
		      erate  the  possible
		      completions.
	      -P prefix
		      prefix  is  added at
		      the   beginning	of
		      each  possible  com‐
		      pletion  after   all
		      other  options  have
		      been applied.
	      -S suffix
		      suffix  is  appended
		      to   each	  possible
		      completion after all
		      other  options  have
		      been applied.
	      -W wordlist
		      The    wordlist	is
		      split   using    the
		      characters   in  the
		      IFS special variable
		      as  delimiters,  and
		      each  resultant word
		      is expanded.   Shell
		      quoting  is  honored
		      within wordlist,	in
		      order  to	 provide a
		      mechanism	 for   the
		      words   to   contain
		      shell metacharacters
		      or characters in the
		      value of	IFS.   The
		      possible completions
		      are  the	members of
		      the  resultant  list
		      which match the word
		      being completed.
	      -X filterpat
		      filterpat	 is a pat‐
		      tern  as	used   for
		      pathname	expansion.
		      It is applied to the
		      list   of	  possible
		      completions   gener‐
		      ated by the  preced‐
		      ing  options and ar‐
		      guments,	and   each
		      completion  matching
		      filterpat is removed
		      from  the	 list.	 A
		      leading ! in filter‐
		      pat negates the pat‐
		      tern;  in this case,
		      any  completion  not
		      matching	 filterpat
		      is removed.

	      The return value is true un‐
	      less an  invalid	option	is
	      supplied,	 an  option  other
	      than -p or  -r  is  supplied
	      without  a name argument, an
	      attempt is made to remove	 a
	      completion specification for
	      a name for which no specifi‐
	      cation  exists,  or an error
	      occurs adding  a	completion
	      specification.

       compopt [-o option] [-DEI] [+o op‐
       tion] [name]
	      Modify   completion  options
	      for each name  according	to
	      the options, or for the cur‐
	      rently-executing	completion
	      if no  names  are	 supplied.
	      If  no  options  are  given,
	      display the  completion  op‐
	      tions  for  each name or the
	      current	completion.    The
	      possible	values	of  option
	      are those valid for the com‐
	      plete   builtin	 described
	      above.   The -D option indi‐
	      cates  that  other  supplied
	      options  should apply to the
	      ``default'' command  comple‐
	      tion;  that  is,	completion
	      attempted on a  command  for
	      which no completion has pre‐
	      viously  been  defined.  The
	      -E  option  indicates   that
	      other    supplied	   options
	      should  apply  to	 ``empty''
	      command completion; that is,
	      completion  attempted  on	 a
	      blank line.  The	-I  option
	      indicates	 that  other  sup‐
	      plied options  should  apply
	      to completion on the initial
	      non-assignment  word  on the
	      line, or after a command de‐
	      limiter  such  as	 ;  or	|,
	      which   is  usually  command
	      name completion.

	      The return value is true un‐
	      less an  invalid	option	is
	      supplied, an attempt is made
	      to  modify the options for a
	      name for which no completion
	      specification exists, or	an
	      output error occurs.

       continue [n]
	      Resume the next iteration of
	      the  enclosing  for,  while,
	      until, or select loop.  If n
	      is specified, resume at  the
	      nth  enclosing loop.  n must
	      be ≥ 1.	If  n  is  greater
	      than the number of enclosing
	      loops,  the  last	 enclosing
	      loop   (the    ``top-level''
	      loop)  is	 resumed.  The re‐
	      turn value is 0 unless n	is
	      not greater than or equal to
	      1.

       declare [-aAfFgiIlnrtux] [-p]
       [name[=value] ...]
       typeset [-aAfFgiIlnrtux] [-p]
       [name[=value] ...]
	      Declare	variables   and/or
	      give them attributes.  If no
	      names are given then display
	      the  values  of	variables.
	      The  -p  option will display
	      the attributes and values of
	      each name.  When -p is  used
	      with  name  arguments, addi‐
	      tional options,  other  than
	      -f   and	-F,  are  ignored.
	      When -p is supplied  without
	      name arguments, it will dis‐
	      play the attributes and val‐
	      ues  of all variables having
	      the attributes specified	by
	      the  additional options.	If
	      no other	options	 are  sup‐
	      plied  with -p, declare will
	      display the  attributes  and
	      values  of  all  shell vari‐
	      ables.  The -f  option  will
	      restrict	 the   display	to
	      shell functions.	The -F op‐
	      tion inhibits the display of
	      function	definitions;  only
	      the  function  name  and at‐
	      tributes	are  printed.	If
	      the extdebug shell option is
	      enabled	using  shopt,  the
	      source file  name	 and  line
	      number  where  each  name is
	      defined  are  displayed	as
	      well.  The -F option implies
	      -f.   The	 -g  option forces
	      variables to be  created	or
	      modified	 at   the   global
	      scope, even when declare	is
	      executed	in  a  shell func‐
	      tion.  It is ignored in  all
	      other  cases.  The -I option
	      causes  local  variables	to
	      inherit  the attributes (ex‐
	      cept the nameref	attribute)
	      and  value  of  any existing
	      variable with the same  name
	      at  a surrounding scope.	If
	      there is no  existing  vari‐
	      able,  the local variable is
	      initially unset.	 The  fol‐
	      lowing  options  can be used
	      to restrict output to  vari‐
	      ables with the specified at‐
	      tribute or to give variables
	      attributes:
	      -a     Each  name	 is an in‐
		     dexed array  variable
		     (see Arrays above).
	      -A     Each name is an asso‐
		     ciative  array  vari‐
		     able   (see    Arrays
		     above).
	      -f     Use   function  names
		     only.
	      -i     The    variable	is
		     treated  as  an inte‐
		     ger; arithmetic eval‐
		     uation  (see   ARITH‐
		     METIC	EVALUATION
		     above)  is	 performed
		     when  the variable is
		     assigned a value.
	      -l     When the variable	is
		     assigned a value, all
		     upper-case characters
		     are    converted	to
		     lower-case.  The  up‐
		     per-case attribute is
		     disabled.
	      -n     Give  each	 name  the
		     nameref	attribute,
		     making it a name ref‐
		     erence   to   another
		     variable.	That other
		     variable  is  defined
		     by the value of name.
		     All  references,  as‐
		     signments,	 and   at‐
		     tribute modifications
		     to name, except those
		     using or changing the
		     -n	 attribute itself,
		     are performed on  the
		     variable	referenced
		     by name's value.  The
		     nameref	 attribute
		     cannot  be applied to
		     array variables.
	      -r     Make names	 readonly.
		     These   names  cannot
		     then be assigned val‐
		     ues by subsequent as‐
		     signment	statements
		     or unset.
	      -t     Give  each	 name  the
		     trace	attribute.
		     Traced  functions in‐
		     herit the	DEBUG  and
		     RETURN traps from the
		     calling  shell.   The
		     trace  attribute  has
		     no	  special  meaning
		     for variables.
	      -u     When the variable	is
		     assigned a value, all
		     lower-case characters
		     are  converted to up‐
		     per-case.	The lower-
		     case   attribute	is
		     disabled.
	      -x     Mark names for export
		     to	  subsequent  com‐
		     mands via	the  envi‐
		     ronment.

	      Using  `+'  instead  of  `-'
	      turns off the attribute  in‐
	      stead,  with  the exceptions
	      that +a and +A  may  not	be
	      used  to destroy array vari‐
	      ables and +r will not remove
	      the   readonly	attribute.
	      When used in a function, de‐
	      clare  and typeset make each
	      name local, as with the  lo‐
	      cal  command,  unless the -g
	      option is	 supplied.   If	 a
	      variable name is followed by
	      =value,  the  value  of  the
	      variable is  set	to  value.
	      When  using -a or -A and the
	      compound	assignment  syntax
	      to  create  array variables,
	      additional attributes do not
	      take effect until subsequent
	      assignments.    The   return
	      value is 0 unless an invalid
	      option  is  encountered,	an
	      attempt is made to define	 a
	      function	    using     ``-f
	      foo=bar'',  an  attempt	is
	      made  to assign a value to a
	      readonly	variable,  an  at‐
	      tempt  is	 made  to assign a
	      value to an  array  variable
	      without  using  the compound
	      assignment syntax	 (see  Ar‐
	      rays   above),  one  of  the
	      names is not a  valid  shell
	      variable name, an attempt is
	      made  to	turn  off readonly
	      status for a readonly  vari‐
	      able,  an attempt is made to
	      turn off array status for an
	      array variable,  or  an  at‐
	      tempt  is	 made to display a
	      non-existent  function  with
	      -f.

       dirs [-clpv] [+n] [-n]
	      Without	options,  displays
	      the list of currently remem‐
	      bered directories.  The  de‐
	      fault display is on a single
	      line  with  directory  names
	      separated by spaces.  Direc‐
	      tories are added to the list
	      with the pushd command;  the
	      popd command removes entries
	      from  the list.  The current
	      directory	 is   always   the
	      first   directory	  in   the
	      stack.
	      -c     Clears the	 directory
		     stack by deleting all
		     of the entries.
	      -l     Produces	a  listing
		     using full pathnames;
		     the  default  listing
		     format  uses  a tilde
		     to	 denote	 the  home
		     directory.
	      -p     Print  the	 directory
		     stack with one  entry
		     per line.
	      -v     Print  the	 directory
		     stack with one  entry
		     per  line,	 prefixing
		     each entry	 with  its
		     index in the stack.
	      +n     Displays  the nth en‐
		     try counting from the
		     left  of	the   list
		     shown  by	dirs  when
		     invoked  without  op‐
		     tions,  starting with
		     zero.
	      -n     Displays the nth  en‐
		     try counting from the
		     right   of	 the  list
		     shown  by	dirs  when
		     invoked  without  op‐
		     tions, starting  with
		     zero.

	      The return value is 0 unless
	      an  invalid  option  is sup‐
	      plied or	n  indexes  beyond
	      the  end	of  the	 directory
	      stack.

       disown [-ar] [-h] [jobspec ... |
       pid ... ]
	      Without options, remove each
	      jobspec from  the	 table	of
	      active  jobs.  If jobspec is
	      not present, and neither the
	      -a nor the -r option is sup‐
	      plied, the  current  job	is
	      used.   If  the -h option is
	      given, each jobspec  is  not
	      removed  from the table, but
	      is marked so that SIGHUP	is
	      not  sent	 to the job if the
	      shell receives a SIGHUP.	If
	      no jobspec is supplied,  the
	      -a option means to remove or
	      mark all jobs; the -r option
	      without  a  jobspec argument
	      restricts operation to  run‐
	      ning jobs.  The return value
	      is  0  unless a jobspec does
	      not specify a valid job.

       echo [-neE] [arg ...]
	      Output the  args,	 separated
	      by  spaces,  followed  by	 a
	      newline.	The return  status
	      is  0  unless  a write error
	      occurs.  If -n is specified,
	      the trailing newline is sup‐
	      pressed.	If the	-e  option
	      is  given, interpretation of
	      the following  backslash-es‐
	      caped characters is enabled.
	      The  -E  option disables the
	      interpretation of these  es‐
	      cape   characters,  even	on
	      systems where they  are  in‐
	      terpreted	 by  default.  The
	      xpg_echo shell option may be
	      used to  dynamically  deter‐
	      mine whether or not echo ex‐
	      pands  these  escape charac‐
	      ters by default.	echo  does
	      not interpret -- to mean the
	      end of options.  echo inter‐
	      prets  the  following escape
	      sequences:
	      \a     alert (bell)
	      \b     backspace
	      \c     suppress further out‐
		     put
	      \e
	      \E     an escape character
	      \f     form feed
	      \n     new line
	      \r     carriage return
	      \t     horizontal tab
	      \v     vertical tab
	      \\     backslash
	      \0nnn  the eight-bit charac‐
		     ter  whose	 value	is
		     the  octal	 value nnn
		     (zero to three  octal
		     digits)
	      \xHH   the eight-bit charac‐
		     ter  whose	 value	is
		     the hexadecimal value
		     HH (one  or  two  hex
		     digits)
	      \uHHHH the  Unicode (ISO/IEC
		     10646)	 character
		     whose  value  is  the
		     hexadecimal     value
		     HHHH (one to four hex
		     digits)
	      \UHHHHHHHH
		     the  Unicode (ISO/IEC
		     10646)	 character
		     whose  value  is  the
		     hexadecimal value HH‐
		     HHHHHH (one to  eight
		     hex digits)

       enable [-a] [-dnps] [-f filename]
       [name ...]
	      Enable  and  disable builtin
	      shell commands.  Disabling a
	      builtin allows a	disk  com‐
	      mand which has the same name
	      as a shell builtin to be ex‐
	      ecuted  without specifying a
	      full pathname,  even  though
	      the  shell normally searches
	      for  builtins  before   disk
	      commands.	  If  -n  is used,
	      each name is disabled;  oth‐
	      erwise,  names  are enabled.
	      For example, to use the test
	      binary found  via	 the  PATH
	      instead of the shell builtin
	      version,	 run  ``enable	-n
	      test''.  The -f option means
	      to load the new builtin com‐
	      mand name from shared object
	      filename,	 on  systems  that
	      support	dynamic	  loading.
	      Bash will use the	 value	of
	      the      BASH_LOADABLES_PATH
	      variable	as  a  colon-sepa‐
	      rated list of directories in
	      which  to	 search	 for file‐
	      name.  The default  is  sys‐
	      tem-dependent.   The  -d op‐
	      tion will delete	a  builtin
	      previously  loaded  with -f.
	      If  no  name  arguments  are
	      given,  or  if the -p option
	      is supplied, a list of shell
	      builtins is  printed.   With
	      no  other	 option arguments,
	      the list consists of all en‐
	      abled shell builtins.  If -n
	      is supplied,  only  disabled
	      builtins are printed.  If -a
	      is    supplied,	the   list
	      printed	  includes     all
	      builtins, with an indication
	      of  whether  or  not each is
	      enabled.	If -s is supplied,
	      the output is restricted	to
	      the  POSIX special builtins.
	      If no options  are  supplied
	      and  a  name  is not a shell
	      builtin, enable will attempt
	      to load name from	 a  shared
	      object named name, as if the
	      command	were  ``enable	-f
	      name  name  .   The   return
	      value  is 0 unless a name is
	      not a shell builtin or there
	      is an error  loading  a  new
	      builtin  from  a	shared ob‐
	      ject.

       eval [arg ...]
	      The args are read	 and  con‐
	      catenated	 together  into	 a
	      single command.	This  com‐
	      mand  is	then read and exe‐
	      cuted by the shell, and  its
	      exit  status  is returned as
	      the value of eval.  If there
	      are no args,  or	only  null
	      arguments, eval returns 0.

       exec [-cl] [-a name] [command [ar‐
       guments]]
	      If  command is specified, it
	      replaces the shell.  No  new
	      process is created.  The ar‐
	      guments become the arguments
	      to  command.   If the -l op‐
	      tion is supplied, the  shell
	      places  a dash at the begin‐
	      ning of the zeroth  argument
	      passed  to command.  This is
	      what login(1) does.  The	-c
	      option  causes command to be
	      executed with an empty envi‐
	      ronment.	If -a is supplied,
	      the shell passes name as the
	      zeroth argument to the  exe‐
	      cuted  command.	If command
	      cannot be executed for  some
	      reason,	a  non-interactive
	      shell exits, unless the  ex‐
	      ecfail  shell  option is en‐
	      abled.  In that case, it re‐
	      turns failure.  An  interac‐
	      tive  shell  returns failure
	      if the file cannot  be  exe‐
	      cuted.  A subshell exits un‐
	      conditionally if exec fails.
	      If command is not specified,
	      any redirections take effect
	      in  the  current	shell, and
	      the return status is 0.	If
	      there  is	 a redirection er‐
	      ror, the return status is 1.

       exit [n]
	      Cause the shell to exit with
	      a status	of  n.	 If  n	is
	      omitted,	the exit status is
	      that of the last command ex‐
	      ecuted.  A trap on  EXIT	is
	      executed	before	the  shell
	      terminates.

       export [-fn] [name[=word]] ...
       export -p
	      The   supplied   names   are
	      marked  for automatic export
	      to the environment of subse‐
	      quently  executed	 commands.
	      If  the  -f option is given,
	      the  names  refer	 to  func‐
	      tions.	If  no	names  are
	      given, or if the	-p  option
	      is supplied, a list of names
	      of all exported variables is
	      printed.	  The	-n  option
	      causes the  export  property
	      to   be  removed	from  each
	      name.  If a variable name is
	      followed by =word, the value
	      of the variable  is  set	to
	      word.    export  returns	an
	      exit status of 0	unless	an
	      invalid  option  is  encoun‐
	      tered, one of the	 names	is
	      not  a  valid shell variable
	      name, or -f is supplied with
	      a name that is not  a  func‐
	      tion.

       fc [-e ename] [-lnr] [first] [last]
       fc -s [pat=rep] [cmd]
	      The  first  form	selects	 a
	      range of commands from first
	      to  last	from  the  history
	      list  and	 displays or edits
	      and re-executes them.  First
	      and last may be specified as
	      a string (to locate the last
	      command beginning with  that
	      string)  or  as a number (an
	      index into the history list,
	      where a negative	number	is
	      used  as	an offset from the
	      current	command	  number).
	      When  listing,  a	 first	or
	      last of 0 is  equivalent	to
	      -1  and  -0 is equivalent to
	      the current command (usually
	      the fc command); otherwise 0
	      is equivalent to -1  and	-0
	      is  invalid.  If last is not
	      specified, it is set to  the
	      current  command for listing
	      (so  that	 ``fc	-l   -10''
	      prints the last 10 commands)
	      and  to first otherwise.	If
	      first is not  specified,	it
	      is  set to the previous com‐
	      mand for editing and -16 for
	      listing.

	      The -n option suppresses the
	      command numbers  when  list‐
	      ing.  The -r option reverses
	      the  order  of the commands.
	      If the -l option	is  given,
	      the  commands  are listed on
	      standard output.	Otherwise,
	      the editor given by ename is
	      invoked on a file containing
	      those commands.  If ename is
	      not given, the value of  the
	      FCEDIT variable is used, and
	      the   value   of	EDITOR	if
	      FCEDIT is not set.  If  nei‐
	      ther  variable is set, vi is
	      used.  When editing is  com‐
	      plete,  the  edited commands
	      are echoed and executed.

	      In the second form,  command
	      is  re-executed  after  each
	      instance of pat is  replaced
	      by  rep.	 Command is inter‐
	      preted  the  same	 as  first
	      above.   A  useful  alias to
	      use  with	 this  is  ``r="fc
	      -s"'',  so  that	typing ``r
	      cc'' runs the  last  command
	      beginning	 with  ``cc''  and
	      typing ``r'' re-executes the
	      last command.

	      If the first form	 is  used,
	      the return value is 0 unless
	      an invalid option is encoun‐
	      tered or first or last spec‐
	      ify  history  lines  out	of
	      range.  If the -e option	is
	      supplied,	 the  return value
	      is the  value  of	 the  last
	      command  executed or failure
	      if an error occurs with  the
	      temporary	 file of commands.
	      If the second form is  used,
	      the return status is that of
	      the command re-executed, un‐
	      less  cmd does not specify a
	      valid history line, in which
	      case fc returns failure.

       fg [jobspec]
	      Resume jobspec in the  fore‐
	      ground, and make it the cur‐
	      rent job.	 If jobspec is not
	      present,	the shell's notion
	      of the current job is  used.
	      The  return value is that of
	      the command placed into  the
	      foreground,  or  failure	if
	      run when job control is dis‐
	      abled or, when run with  job
	      control  enabled, if jobspec
	      does not specify a valid job
	      or jobspec specifies  a  job
	      that was started without job
	      control.

       getopts optstring name [arg ...]
	      getopts  is  used	 by  shell
	      procedures  to  parse  posi‐
	      tional   parameters.    opt‐
	      string contains  the  option
	      characters to be recognized;
	      if  a  character is followed
	      by a colon,  the	option	is
	      expected	to  have  an argu‐
	      ment, which should be  sepa‐
	      rated   from   it	 by  white
	      space.  The colon and  ques‐
	      tion mark characters may not
	      be  used	as  option charac‐
	      ters.  Each time it  is  in‐
	      voked,  getopts  places  the
	      next  option  in	the  shell
	      variable	name, initializing
	      name if it does  not  exist,
	      and  the	index  of the next
	      argument	to  be	 processed
	      into  the	 variable  OPTIND.
	      OPTIND is initialized  to	 1
	      each  time  the  shell  or a
	      shell  script  is	  invoked.
	      When  an	option requires an
	      argument,	  getopts   places
	      that argument into the vari‐
	      able OPTARG.  The shell does
	      not  reset  OPTIND automati‐
	      cally; it must  be  manually
	      reset between multiple calls
	      to  getopts  within the same
	      shell invocation	if  a  new
	      set  of  parameters is to be
	      used.

	      When the end of  options	is
	      encountered,  getopts  exits
	      with a return value  greater
	      than zero.  OPTIND is set to
	      the  index of the first non-
	      option argument, and name is
	      set to ?.

	      getopts normally parses  the
	      positional  parameters,  but
	      if more arguments	 are  sup‐
	      plied as arg values, getopts
	      parses those instead.

	      getopts can report errors in
	      two   ways.   If	the  first
	      character of optstring is	 a
	      colon,  silent error report‐
	      ing is used.  In normal  op‐
	      eration, diagnostic messages
	      are printed when invalid op‐
	      tions  or missing option ar‐
	      guments are encountered.	If
	      the variable OPTERR  is  set
	      to 0, no error messages will
	      be  displayed,  even  if the
	      first character of optstring
	      is not a colon.

	      If  an  invalid  option	is
	      seen,  getopts places ? into
	      name  and,  if  not  silent,
	      prints  an error message and
	      unsets OPTARG.   If  getopts
	      is  silent, the option char‐
	      acter found is placed in OP‐
	      TARG and no diagnostic  mes‐
	      sage is printed.

	      If  a  required  argument is
	      not found,  and  getopts	is
	      not  silent, a question mark
	      (?) is placed in	name,  OP‐
	      TARG  is	unset, and a diag‐
	      nostic message  is  printed.
	      If getopts is silent, then a
	      colon  (:) is placed in name
	      and OPTARG is set to the op‐
	      tion character found.

	      getopts returns true  if	an
	      option, specified or unspec‐
	      ified, is found.	It returns
	      false  if the end of options
	      is encountered or	 an  error
	      occurs.

       hash [-lr] [-p filename] [-dt]
       [name]
	      Each  time  hash is invoked,
	      the  full	 pathname  of  the
	      command  name  is determined
	      by searching the directories
	      in  $PATH	 and   remembered.
	      Any    previously-remembered
	      pathname is  discarded.	If
	      the  -p  option is supplied,
	      no path search is performed,
	      and filename is used as  the
	      full  filename  of  the com‐
	      mand.  The -r option  causes
	      the  shell to forget all re‐
	      membered locations.  The	-d
	      option  causes  the shell to
	      forget the remembered  loca‐
	      tion  of	each name.  If the
	      -t option is  supplied,  the
	      full  pathname to which each
	      name corresponds is printed.
	      If multiple  name	 arguments
	      are  supplied  with  -t, the
	      name is printed  before  the
	      hashed  full  pathname.  The
	      -l option causes	output	to
	      be  displayed  in	 a  format
	      that may be reused as input.
	      If no arguments  are  given,
	      or  if  only -l is supplied,
	      information about remembered
	      commands	is  printed.   The
	      return status is true unless
	      a	 name  is  not found or an
	      invalid option is supplied.

       help [-dms] [pattern]
	      Display helpful  information
	      about  builtin commands.	If
	      pattern is  specified,  help
	      gives  detailed  help on all
	      commands	matching  pattern;
	      otherwise	 help  for all the
	      builtins and  shell  control
	      structures is printed.
	      -d     Display  a	 short de‐
		     scription	 of   each
		     pattern
	      -m     Display  the descrip‐
		     tion of each  pattern
		     in	  a   manpage-like
		     format
	      -s     Display only a  short
		     usage   synopsis  for
		     each pattern

	      The return status is  0  un‐
	      less no command matches pat‐
	      tern.

       history [n]
       history -c
       history -d offset
       history -d start-end
       history -anrw [filename]
       history -p arg [arg ...]
       history -s arg [arg ...]
	      With no options, display the
	      command  history	list  with
	      line numbers.  Lines  listed
	      with a * have been modified.
	      An  argument of n lists only
	      the last n  lines.   If  the
	      shell  variable HISTTIMEFOR‐
	      MAT is set and not null,	it
	      is  used	as a format string
	      for strftime(3)  to  display
	      the  time	 stamp	associated
	      with each displayed  history
	      entry.  No intervening blank
	      is  printed between the for‐
	      matted time  stamp  and  the
	      history  line.   If filename
	      is supplied, it is  used	as
	      the   name  of  the  history
	      file; if not, the	 value	of
	      HISTFILE	is used.  Options,
	      if supplied, have	 the  fol‐
	      lowing meanings:
	      -c     Clear   the   history
		     list by deleting  all
		     the entries.
	      -d offset
		     Delete   the  history
		     entry   at	  position
		     offset.  If offset is
		     negative,	it  is in‐
		     terpreted as relative
		     to one  greater  than
		     the  last history po‐
		     sition,  so  negative
		     indices   count  back
		     from the end  of  the
		     history, and an index
		     of	 -1  refers to the
		     current  history	-d
		     command.
	      -d start-end
		     Delete  the  range of
		     history  entries  be‐
		     tween positions start
		     and  end,	inclusive.
		     Positive and negative
		     values for start  and
		     end  are  interpreted
		     as described above.
	      -a     Append  the   ``new''
		     history  lines to the
		     history file.   These
		     are history lines en‐
		     tered  since  the be‐
		     ginning of	 the  cur‐
		     rent   bash  session,
		     but not  already  ap‐
		     pended to the history
		     file.
	      -n     Read    the   history
		     lines   not   already
		     read from the history
		     file into the current
		     history  list.  These
		     are lines appended to
		     the   history    file
		     since  the	 beginning
		     of the  current  bash
		     session.
	      -r     Read  the contents of
		     the history file  and
		     append  them  to  the
		     current history list.
	      -w     Write   the   current
		     history  list  to the
		     history  file,  over‐
		     writing  the  history
		     file's contents.
	      -p     Perform history  sub‐
		     stitution on the fol‐
		     lowing  args and dis‐
		     play  the	result	on
		     the  standard output.
		     Does  not	store  the
		     results  in  the his‐
		     tory list.	 Each  arg
		     must   be	quoted	to
		     disable  normal  his‐
		     tory expansion.
	      -s     Store the args in the
		     history   list  as	 a
		     single  entry.    The
		     last  command  in the
		     history list  is  re‐
		     moved before the args
		     are added.

	      If  the HISTTIMEFORMAT vari‐
	      able is set, the time  stamp
	      information  associated with
	      each history entry is  writ‐
	      ten  to  the  history  file,
	      marked with the history com‐
	      ment  character.	 When  the
	      history  file is read, lines
	      beginning with  the  history
	      comment  character  followed
	      immediately by a	digit  are
	      interpreted   as	timestamps
	      for  the	following  history
	      entry.   The return value is
	      0 unless an  invalid  option
	      is encountered, an error oc‐
	      curs  while reading or writ‐
	      ing the history file, an in‐
	      valid  offset  or	 range	is
	      supplied	as  an argument to
	      -d, or the history expansion
	      supplied as an  argument	to
	      -p fails.

       jobs [-lnprs] [ jobspec ... ]
       jobs -x command [ args ... ]
	      The first form lists the ac‐
	      tive jobs.  The options have
	      the following meanings:
	      -l     List  process  IDs in
		     addition to the  nor‐
		     mal information.
	      -n     Display   information
		     only about jobs  that
		     have  changed  status
		     since  the	 user  was
		     last    notified	of
		     their status.
	      -p     List only the process
		     ID	  of   the   job's
		     process group leader.
	      -r     Display  only running
		     jobs.
	      -s     Display only  stopped
		     jobs.

	      If  jobspec is given, output
	      is restricted to information
	      about that job.  The  return
	      status  is  0  unless an in‐
	      valid option is  encountered
	      or  an  invalid  jobspec	is
	      supplied.

	      If the  -x  option  is  sup‐
	      plied,   jobs  replaces  any
	      jobspec found in command	or
	      args  with the corresponding
	      process group ID,	 and  exe‐
	      cutes   command  passing	it
	      args,  returning	its   exit
	      status.

       kill [-s sigspec | -n signum |
       -sigspec] [pid | jobspec] ...
       kill -l|-L [sigspec | exit_status]
	      Send  the	 signal	 named	by
	      sigspec  or  signum  to  the
	      processes	 named	by  pid or
	      jobspec.	sigspec is  either
	      a	  case-insensitive  signal
	      name such as  SIGKILL  (with
	      or  without  the SIG prefix)
	      or a signal  number;  signum
	      is   a  signal  number.	If
	      sigspec is not present, then
	      SIGTERM is assumed.  An  ar‐
	      gument  of -l lists the sig‐
	      nal names.  If any arguments
	      are  supplied  when  -l	is
	      given, the names of the sig‐
	      nals  corresponding  to  the
	      arguments	 are  listed,  and
	      the return status is 0.  The
	      exit_status  argument  to -l
	      is a number  specifying  ei‐
	      ther  a signal number or the
	      exit  status  of	a  process
	      terminated by a signal.  The
	      -L  option  is equivalent to
	      -l.  kill returns true if at
	      least one	 signal	 was  suc‐
	      cessfully	 sent, or false if
	      an error occurs  or  an  in‐
	      valid option is encountered.

       let arg [arg ...]
	      Each  arg	 is  an arithmetic
	      expression to  be	 evaluated
	      (see  ARITHMETIC	EVALUATION
	      above).	If  the	 last  arg
	      evaluates	 to 0, let returns
	      1; 0 is returned otherwise.

       local [option] [name[=value] ... |
       - ]
	      For each argument,  a  local
	      variable	named name is cre‐
	      ated,  and  assigned  value.
	      The option can be any of the
	      options accepted by declare.
	      When  local is used within a
	      function,	 it   causes   the
	      variable name to have a vis‐
	      ible   scope  restricted	to
	      that function and its  chil‐
	      dren.  If name is -, the set
	      of shell options is made lo‐
	      cal to the function in which
	      local  is invoked: shell op‐
	      tions changed using the  set
	      builtin  inside the function
	      are restored to their origi‐
	      nal values when the function
	      returns.	The restore is ef‐
	      fected as if a series of set
	      commands	were  executed	to
	      restore the values that were
	      in  place	 before	 the func‐
	      tion.  With no operands, lo‐
	      cal writes a list	 of  local
	      variables	 to  the  standard
	      output.  It is an	 error	to
	      use  local when not within a
	      function.	 The return status
	      is 0 unless  local  is  used
	      outside  a  function, an in‐
	      valid name is  supplied,	or
	      name is a readonly variable.

       logout Exit a login shell.

       mapfile [-d delim] [-n count] [-O
       origin] [-s count] [-t] [-u fd] [-C
       callback] [-c quantum] [array]
       readarray [-d delim] [-n count] [-O
       origin] [-s count] [-t] [-u fd] [-C
       callback] [-c quantum] [array]
	      Read lines from the standard
	      input into the indexed array
	      variable array, or from file
	      descriptor  fd if the -u op‐
	      tion is supplied.	 The vari‐
	      able MAPFILE is the  default
	      array.	Options,  if  sup‐
	      plied,  have  the	 following
	      meanings:
	      -d     The  first	 character
		     of delim is  used	to
		     terminate	each input
		     line,   rather   than
		     newline.  If delim is
		     the   empty   string,
		     mapfile  will  termi‐
		     nate  a  line when it
		     reads a  NUL  charac‐
		     ter.
	      -n     Copy  at  most  count
		     lines.  If	 count	is
		     0,	  all	lines  are
		     copied.
	      -O     Begin  assigning	to
		     array  at	index ori‐
		     gin.  The default in‐
		     dex is 0.
	      -s     Discard   the   first
		     count lines read.
	      -t     Remove a trailing de‐
		     lim (default newline)
		     from each line read.
	      -u     Read  lines from file
		     descriptor fd instead
		     of the  standard  in‐
		     put.
	      -C     Evaluate	  callback
		     each   time   quantum
		     lines  are read.  The
		     -c	 option	 specifies
		     quantum.
	      -c     Specify the number of
		     lines   read  between
		     each  call	 to  call‐
		     back.

	      If  -C  is specified without
	      -c, the default  quantum	is
	      5000.    When   callback	is
	      evaluated,  it  is  supplied
	      the  index of the next array
	      element to be  assigned  and
	      the  line	 to be assigned to
	      that element  as	additional
	      arguments.     callback	is
	      evaluated after the line	is
	      read  but	 before	 the array
	      element is assigned.

	      If not supplied with an  ex‐
	      plicit  origin, mapfile will
	      clear array before assigning
	      to it.

	      mapfile returns successfully
	      unless an invalid option	or
	      option argument is supplied,
	      array  is	 invalid  or unas‐
	      signable, or if array is not
	      an indexed array.

       popd [-n] [+n] [-n]
	      Removes entries from the di‐
	      rectory stack.  The elements
	      are numbered from 0 starting
	      at   the	 first	 directory
	      listed by dirs.  With no ar‐
	      guments,	popd  removes  the
	      top   directory	from   the
	      stack,  and  changes  to the
	      new  top	directory.   Argu‐
	      ments, if supplied, have the
	      following meanings:
	      -n     Suppresses the normal
		     change  of	 directory
		     when removing  direc‐
		     tories    from    the
		     stack, so	that  only
		     the  stack is manipu‐
		     lated.
	      +n     Removes the nth entry
		     counting	from   the
		     left   of	 the  list
		     shown by dirs, start‐
		     ing with  zero,  from
		     the stack.	 For exam‐
		     ple:  ``popd +0'' re‐
		     moves the	first  di‐
		     rectory,  ``popd +1''
		     the second.
	      -n     Removes the nth entry
		     counting	from   the
		     right   of	 the  list
		     shown by dirs, start‐
		     ing with  zero.   For
		     example:  ``popd -0''
		     removes the last  di‐
		     rectory,  ``popd -1''
		     the next to last.

	      If the top  element  of  the
	      directory stack is modified,
	      and  the	-n  option was not
	      supplied, popd uses  the	cd
	      builtin to change to the di‐
	      rectory  at  the	top of the
	      stack.   If  the	cd  fails,
	      popd   returns   a  non-zero
	      value.

	      Otherwise,   popd	   returns
	      false  if	 an invalid option
	      is encountered,  the  direc‐
	      tory  stack  is  empty, or a
	      non-existent directory stack
	      entry is specified.

	      If the popd command is  suc‐
	      cessful,	bash  runs dirs to
	      show the final  contents	of
	      the directory stack, and the
	      return status is 0.

       printf [-v var] format [arguments]
	      Write  the  formatted  argu‐
	      ments to the standard output
	      under  the  control  of  the
	      format.	 The   -v   option
	      causes the output to be  as‐
	      signed  to  the variable var
	      rather than being printed to
	      the standard output.

	      The format  is  a	 character
	      string  which contains three
	      types  of	  objects:   plain
	      characters, which are simply
	      copied  to  standard output,
	      character escape	sequences,
	      which   are   converted  and
	      copied to the standard  out‐
	      put,  and	 format specifica‐
	      tions, each of which  causes
	      printing of the next succes‐
	      sive  argument.  In addition
	      to  the  standard	 printf(1)
	      format	   specifications,
	      printf interprets	 the  fol‐
	      lowing extensions:
	      %b     causes  printf to ex‐
		     pand backslash escape
		     sequences in the cor‐
		     responding	  argument
		     in	 the  same  way as
		     echo -e.
	      %q     causes printf to out‐
		     put the corresponding
		     argument in a  format
		     that can be reused as
		     shell input.
	      %Q     like  %q, but applies
		     any  supplied  preci‐
		     sion  to the argument
		     before quoting it.
	      %(datefmt)T
		     causes printf to out‐
		     put   the	 date-time
		     string resulting from
		     using  datefmt  as	 a
		     format   string   for
		     strftime(3).      The
		     corresponding   argu‐
		     ment  is  an  integer
		     representing the num‐
		     ber of seconds  since
		     the  epoch.  Two spe‐
		     cial argument  values
		     may  be used: -1 rep‐
		     resents  the  current
		     time,  and	 -2 repre‐
		     sents  the	 time  the
		     shell   was  invoked.
		     If	 no  argument	is
		     specified, conversion
		     behaves  as if -1 had
		     been given.  This	is
		     an	 exception  to the
		     usual  printf  behav‐
		     ior.

	      The  %b,	%q,  and %T direc‐
	      tives  all  use  the   field
	      width  and  precision  argu‐
	      ments from the format speci‐
	      fication and write that many
	      bytes from (or use that wide
	      a field  for)  the  expanded
	      argument, which usually con‐
	      tains  more  characters than
	      the original.

	      Arguments to non-string for‐
	      mat specifiers  are  treated
	      as  C constants, except that
	      a leading plus or minus sign
	      is allowed, and if the lead‐
	      ing character is a single or
	      double quote, the	 value	is
	      the  ASCII value of the fol‐
	      lowing character.

	      The format is reused as nec‐
	      essary to consume all of the
	      arguments.   If  the  format
	      requires more arguments than
	      are supplied, the extra for‐
	      mat specifications behave as
	      if  a  zero  value  or  null
	      string, as appropriate,  had
	      been  supplied.	The return
	      value is	zero  on  success,
	      non-zero on failure.

       pushd [-n] [+n] [-n]
       pushd [-n] [dir]
	      Adds  a directory to the top
	      of the directory	stack,	or
	      rotates  the  stack,  making
	      the new top of the stack the
	      current  working	directory.
	      With no arguments, pushd ex‐
	      changes the top two elements
	      of the directory stack.  Ar‐
	      guments,	if  supplied, have
	      the following meanings:
	      -n     Suppresses the normal
		     change  of	 directory
		     when    rotating	or
		     adding directories to
		     the  stack,  so  that
		     only the stack is ma‐
		     nipulated.
	      +n     Rotates  the stack so
		     that the  nth  direc‐
		     tory  (counting  from
		     the left of the  list
		     shown by dirs, start‐
		     ing  with zero) is at
		     the top.
	      -n     Rotates the stack	so
		     that  the	nth direc‐
		     tory  (counting  from
		     the right of the list
		     shown by dirs, start‐
		     ing  with zero) is at
		     the top.
	      dir    Adds dir to  the  di‐
		     rectory  stack at the
		     top

	      After  the  stack	 has  been
	      modified,	 if  the -n option
	      was not supplied, pushd uses
	      the cd builtin to change	to
	      the  directory at the top of
	      the stack.  If the cd fails,
	      pushd  returns  a	  non-zero
	      value.

	      Otherwise,  if  no arguments
	      are supplied, pushd  returns
	      0 unless the directory stack
	      is empty.	 When rotating the
	      directory	 stack,	 pushd re‐
	      turns 0 unless the directory
	      stack is empty or a  non-ex‐
	      istent  directory stack ele‐
	      ment is specified.

	      If the pushd command is suc‐
	      cessful, bash runs  dirs	to
	      show  the	 final contents of
	      the directory stack.

       pwd [-LP]
	      Print the absolute  pathname
	      of  the  current working di‐
	      rectory.	   The	  pathname
	      printed contains no symbolic
	      links  if	 the  -P option is
	      supplied or the -o  physical
	      option  to  the  set builtin
	      command is enabled.  If  the
	      -L option is used, the path‐
	      name   printed  may  contain
	      symbolic links.  The  return
	      status  is 0 unless an error
	      occurs  while  reading   the
	      name  of	the current direc‐
	      tory or an invalid option is
	      supplied.

       read [-ers] [-a aname] [-d delim]
       [-i text] [-n nchars] [-N nchars]
       [-p prompt] [-t timeout] [-u fd]
       [name ...]
	      One line is  read	 from  the
	      standard	input, or from the
	      file descriptor fd  supplied
	      as an argument to the -u op‐
	      tion,  split  into  words as
	      described above  under  Word
	      Splitting,   and	the  first
	      word  is	assigned  to   the
	      first  name, the second word
	      to the second name,  and	so
	      on.  If there are more words
	      than  names,  the	 remaining
	      words and their  intervening
	      delimiters  are  assigned to
	      the last name.  If there are
	      fewer words  read	 from  the
	      input stream than names, the
	      remaining names are assigned
	      empty  values.   The charac‐
	      ters  in	IFS  are  used	to
	      split  the  line	into words
	      using  the  same	rules  the
	      shell   uses  for	 expansion
	      (described above under  Word
	      Splitting).   The	 backslash
	      character (\) may be used to
	      remove any  special  meaning
	      for  the next character read
	      and for  line  continuation.
	      Options,	if  supplied, have
	      the following meanings:
	      -a aname
		     The  words	 are   as‐
		     signed  to sequential
		     indices of the  array
		     variable	    aname,
		     starting at 0.  aname
		     is unset  before  any
		     new  values  are  as‐
		     signed.   Other  name
		     arguments	 are   ig‐
		     nored.
	      -d delim
		     The  first	 character
		     of	 delim	is used to
		     terminate	the  input
		     line,   rather   than
		     newline.  If delim is
		     the   empty   string,
		     read will terminate a
		     line  when it reads a
		     NUL character.
	      -e     If the standard input
		     is coming from a ter‐
		     minal, readline  (see
		     READLINE	above)	is
		     used  to  obtain  the
		     line.   Readline uses
		     the current  (or  de‐
		     fault,  if line edit‐
		     ing  was  not  previ‐
		     ously active) editing
		     settings,	 but  uses
		     readline's	   default
		     filename completion.
	      -i text
		     If	 readline is being
		     used  to	read   the
		     line,  text is placed
		     into   the	   editing
		     buffer before editing
		     begins.
	      -n nchars
		     read   returns  after
		     reading nchars  char‐
		     acters   rather  than
		     waiting  for  a  com‐
		     plete  line of input,
		     but honors	 a  delim‐
		     iter  if  fewer  than
		     nchars characters are
		     read before  the  de‐
		     limiter.
	      -N nchars
		     read   returns  after
		     reading	   exactly
		     nchars	characters
		     rather  than  waiting
		     for  a  complete line
		     of input, unless  EOF
		     is	  encountered	or
		     read times out.   De‐
		     limiter	characters
		     encountered  in   the
		     input are not treated
		     specially	and do not
		     cause read to  return
		     until  nchars charac‐
		     ters are  read.   The
		     result  is	 not split
		     on the characters	in
		     IFS;  the	intent	is
		     that the variable	is
		     assigned  exactly the
		     characters read (with
		     the   exception	of
		     backslash; see the -r
		     option below).
	      -p prompt
		     Display   prompt	on
		     standard error, with‐
		     out a  trailing  new‐
		     line, before attempt‐
		     ing  to  read any in‐
		     put.  The	prompt	is
		     displayed only if in‐
		     put  is coming from a
		     terminal.
	      -r     Backslash	does   not
		     act   as	an  escape
		     character.	 The back‐
		     slash  is	considered
		     to	 be  part  of  the
		     line.  In particular,
		     a	 backslash-newline
		     pair  may not then be
		     used as a	line  con‐
		     tinuation.
	      -s     Silent  mode.  If in‐
		     put is coming from	 a
		     terminal,	characters
		     are not echoed.
	      -t timeout
		     Cause  read  to  time
		     out  and return fail‐
		     ure  if  a	  complete
		     line  of  input (or a
		     specified	number	of
		     characters)   is  not
		     read  within  timeout
		     seconds.  timeout may
		     be	 a  decimal number
		     with   a	fractional
		     portion following the
		     decimal  point.  This
		     option is only effec‐
		     tive if read is read‐
		     ing input from a ter‐
		     minal, pipe, or other
		     special file; it  has
		     no	 effect when read‐
		     ing   from	   regular
		     files.  If read times
		     out,  read	 saves any
		     partial  input   read
		     into   the	 specified
		     variable  name.	If
		     timeout  is  0,  read
		     returns  immediately,
		     without   trying	to
		     read any  data.   The
		     exit  status  is 0 if
		     input is available on
		     the  specified   file
		     descriptor,   or  the
		     read will return EOF,
		     non-zero	otherwise.
		     The  exit	status	is
		     greater than  128	if
		     the  timeout  is  ex‐
		     ceeded.
	      -u fd  Read input from  file
		     descriptor fd.

	      If  no  names  are supplied,
	      the line read,  without  the
	      ending  delimiter but other‐
	      wise unmodified, is assigned
	      to the variable REPLY.   The
	      exit  status is zero, unless
	      end-of-file is  encountered,
	      read  times  out	(in  which
	      case the status  is  greater
	      than  128),  a  variable as‐
	      signment error (such as  as‐
	      signing  to a readonly vari‐
	      able) occurs, or an  invalid
	      file  descriptor is supplied
	      as the argument to -u.

       readonly [-aAf] [-p] [name[=word]
       ...]
	      The given names  are  marked
	      readonly;	  the	values	of
	      these  names  may	  not	be
	      changed  by  subsequent  as‐
	      signment.	 If the -f  option
	      is  supplied,  the functions
	      corresponding to	the  names
	      are  so  marked.	The -a op‐
	      tion restricts the variables
	      to indexed  arrays;  the	-A
	      option  restricts	 the vari‐
	      ables to associative arrays.
	      If  both	options	 are  sup‐
	      plied,  -A takes precedence.
	      If  no  name  arguments  are
	      given,  or  if the -p option
	      is supplied, a list  of  all
	      readonly	names  is printed.
	      The  other  options  may	be
	      used  to restrict the output
	      to a subset of  the  set	of
	      readonly	names.	The -p op‐
	      tion  causes  output  to	be
	      displayed	 in  a format that
	      may be reused as input.	If
	      a	 variable name is followed
	      by =word, the value  of  the
	      variable	is  set	 to  word.
	      The return status is  0  un‐
	      less  an	invalid	 option is
	      encountered,  one	  of   the
	      names  is	 not a valid shell
	      variable name, or -f is sup‐
	      plied with a  name  that	is
	      not a function.

       return [n]
	      Causes  a	 function  to stop
	      executing	 and  return   the
	      value  specified by n to its
	      caller.  If  n  is  omitted,
	      the return status is that of
	      the last command executed in
	      the  function  body.  If re‐
	      turn is executed by  a  trap
	      handler,	the  last  command
	      used to determine the status
	      is the last command executed
	      before the trap handler.	If
	      return is executed during	 a
	      DEBUG trap, the last command
	      used to determine the status
	      is the last command executed
	      by  the  trap handler before
	      return was invoked.  If  re‐
	      turn is used outside a func‐
	      tion,  but  during execution
	      of  a  script   by   the	 .
	      (source)	command, it causes
	      the shell to stop	 executing
	      that  script  and return ei‐
	      ther n or the exit status of
	      the  last	 command  executed
	      within  the  script  as  the
	      exit status of  the  script.
	      If n is supplied, the return
	      value  is its least signifi‐
	      cant  8  bits.   The  return
	      status is non-zero if return
	      is  supplied  a  non-numeric
	      argument, or is used outside
	      a function  and  not  during
	      execution	 of  a script by .
	      or source.  Any command  as‐
	      sociated	 with  the  RETURN
	      trap is executed before exe‐
	      cution  resumes  after   the
	      function or script.

       set [-abefhkmnptuvxBCEHPT] [-o op‐
       tion-name] [--] [-] [arg ...]
       set [+abefhkmnptuvxBCEHPT] [+o op‐
       tion-name] [--] [-] [arg ...]
	      Without options, display the
	      name and value of each shell
	      variable	in  a  format that
	      can be reused as	input  for
	      setting	or  resetting  the
	      currently-set	variables.
	      Read-only	 variables  cannot
	      be reset.	  In  posix  mode,
	      only   shell  variables  are
	      listed.	 The   output	is
	      sorted according to the cur‐
	      rent  locale.   When options
	      are specified, they  set	or
	      unset shell attributes.  Any
	      arguments	  remaining  after
	      option	processing     are
	      treated  as  values  for the
	      positional  parameters   and
	      are  assigned,  in order, to
	      $1, $2, ...   $n.	  Options,
	      if  specified, have the fol‐
	      lowing meanings:
	      -a      Each   variable	or
		      function	 that	is
		      created or  modified
		      is  given the export
		      attribute and marked
		      for  export  to  the
		      environment  of sub‐
		      sequent commands.
	      -b      Report the status of
		      terminated     back‐
		      ground  jobs immedi‐
		      ately,  rather  than
		      before the next pri‐
		      mary  prompt.   This
		      is  effective   only
		      when  job control is
		      enabled.
	      -e      Exit immediately	if
		      a	  pipeline  (which
		      may  consist  of	 a
		      single  simple  com‐
		      mand), a list, or	 a
		      compound	   command
		      (see  SHELL  GRAMMAR
		      above), exits with a
		      non-zero	   status.
		      The shell	 does  not
		      exit  if the command
		      that fails  is  part
		      of  the command list
		      immediately  follow‐
		      ing a while or until
		      keyword, part of the
		      test  following  the
		      if or elif  reserved
		      words,  part  of any
		      command executed	in
		      a	 && or || list ex‐
		      cept   the   command
		      following	 the final
		      && or ||,	 any  com‐
		      mand  in	a pipeline
		      but the last, or	if
		      the command's return
		      value  is	 being in‐
		      verted with !.  If a
		      compound	   command
		      other  than  a  sub‐
		      shell returns a non-
		      zero status  because
		      a	  command   failed
		      while -e	was  being
		      ignored,	the  shell
		      does  not	 exit.	 A
		      trap on ERR, if set,
		      is  executed  before
		      the   shell   exits.
		      This  option applies
		      to the  shell  envi‐
		      ronment	and   each
		      subshell environment
		      separately (see COM‐
		      MAND EXECUTION ENVI‐
		      RONMENT above),  and
		      may  cause subshells
		      to exit before  exe‐
		      cuting  all the com‐
		      mands  in	 the  sub‐
		      shell.

		      If  a  compound com‐
		      mand or shell  func‐
		      tion  executes  in a
		      context where -e	is
		      being  ignored, none
		      of the commands exe‐
		      cuted   within   the
		      compound	command or
		      function	body  will
		      be  affected  by the
		      -e setting, even	if
		      -e is set and a com‐
		      mand returns a fail‐
		      ure  status.   If	 a
		      compound command	or
		      shell  function sets
		      -e  while	 executing
		      in  a  context where
		      -e is ignored,  that
		      setting	will   not
		      have any effect  un‐
		      til   the	  compound
		      command or the  com‐
		      mand  containing the
		      function	call  com‐
		      pletes.
	      -f      Disable pathname ex‐
		      pansion.
	      -h      Remember	the  loca‐
		      tion of commands	as
		      they  are	 looked up
		      for execution.  This
		      is  enabled  by  de‐
		      fault.
	      -k      All arguments in the
		      form  of	assignment
		      statements       are
		      placed  in the envi‐
		      ronment for  a  com‐
		      mand, not just those
		      that   precede   the
		      command name.
	      -m      Monitor  mode.   Job
		      control  is enabled.
		      This option is on by
		      default for interac‐
		      tive shells on  sys‐
		      tems that support it
		      (see   JOB   CONTROL
		      above).	       All
		      processes	 run  in a
		      separate	   process
		      group.  When a back‐
		      ground	job   com‐
		      pletes,  the   shell
		      prints  a	 line con‐
		      taining	its   exit
		      status.
	      -n      Read commands but do
		      not   execute  them.
		      This may be used	to
		      check a shell script
		      for  syntax  errors.
		      This is  ignored	by
		      interactive shells.
	      -o option-name
		      The  option-name can
		      be one of	 the  fol‐
		      lowing:
		      allexport
			      Same as -a.
		      braceexpand
			      Same as -B.
		      emacs   Use	an
			      emacs-style
			      command line
			      editing  in‐
			      terface.
			      This  is en‐
			      abled by de‐
			      fault   when
			      the shell is
			      interactive,
			      unless   the
			      shell	is
			      started with
			      the
			      --noediting
			      option.
			      This    also
			      affects  the
			      editing  in‐
			      terface used
			      for read -e.
		      errexit Same as -e.
		      errtrace
			      Same as -E.
		      functrace
			      Same as -T.
		      hashall Same as -h.
		      histexpand
			      Same as -H.
		      history Enable  com‐
			      mand    his‐
			      tory, as de‐
			      scribed
			      above  under
			      HISTORY.
			      This  option
			      is on by de‐
			      fault in in‐
			      teractive
			      shells.
		      ignoreeof
			      The   effect
			      is as if the
			      shell   com‐
			      mand   ``IG‐
			      NOREEOF=10''
			      had been ex‐
			      ecuted  (see
			      Shell  Vari‐
			      ables
			      above).
		      keyword Same as -k.
		      monitor Same as -m.
		      noclobber
			      Same as -C.
		      noexec  Same as -n.
		      noglob  Same as -f.
		      nolog   Currently
			      ignored.
		      notify  Same as -b.
		      nounset Same as -u.
		      onecmd  Same as -t.
		      physical
			      Same as -P.
		      pipefail
			      If  set, the
			      return value
			      of	 a
			      pipeline	is
			      the value of
			      the     last
			      (rightmost)
			      command	to
			      exit with	 a
			      non-zero
			      status,	or
			      zero if  all
			      commands	in
			      the pipeline
			      exit    suc‐
			      cessfully.
			      This  option
			      is  disabled
			      by default.
		      posix   Change   the
			      behavior	of
			      bash   where
			      the  default
			      operation
			      differs from
			      the    POSIX
			      standard	to
			      match    the
			      standard
			      (posix
			      mode).   See
			      SEE ALSO be‐
			      low   for	 a
			      reference to
			      a	  document
			      that details
			      how    posix
			      mode affects
			      bash's   be‐
			      havior.
		      privileged
			      Same as -p.
		      verbose Same as -v.
		      vi      Use   a  vi-
			      style   com‐
			      mand    line
			      editing  in‐
			      terface.
			      This    also
			      affects  the
			      editing  in‐
			      terface used
			      for read -e.
		      xtrace  Same as -x.
		      If  -o  is  supplied
		      with no option-name,
		      the  values  of  the
		      current options  are
		      printed.	 If  +o is
		      supplied with no op‐
		      tion-name, a  series
		      of  set  commands to
		      recreate the current
		      option  settings	is
		      displayed	  on   the
		      standard output.
	      -p      Turn  on	privileged
		      mode.  In this mode,
		      the     $ENV     and
		      $BASH_ENV files  are
		      not processed, shell
		      functions	  are  not
		      inherited	 from  the
		      environment, and the
		      SHELLOPTS, BASHOPTS,
		      CDPATH,  and GLOBIG‐
		      NORE  variables,	if
		      they  appear  in the
		      environment, are ig‐
		      nored.  If the shell
		      is started with  the
		      effective	      user
		      (group) id not equal
		      to  the  real   user
		      (group)  id, and the
		      -p  option  is   not
		      supplied,	 these ac‐
		      tions are taken  and
		      the  effective  user
		      id  is  set  to  the
		      real  user  id.	If
		      the  -p  option	is
		      supplied at startup,
		      the  effective  user
		      id  is  not   reset.
		      Turning  this option
		      off causes  the  ef‐
		      fective	user   and
		      group ids to be  set
		      to the real user and
		      group ids.
	      -r      Enable	restricted
		      shell  mode.    This
		      option cannot be un‐
		      set once it has been
		      set.
	      -t      Exit  after  reading
		      and  executing   one
		      command.
	      -u      Treat   unset  vari‐
		      ables and parameters
		      other than the  spe‐
		      cial  parameters "@"
		      and  "*",	 or  array
		      variables	      sub‐
		      scripted with "@" or
		      "*",  as	an   error
		      when  performing pa‐
		      rameter	expansion.
		      If  expansion is at‐
		      tempted on an  unset
		      variable	or parame‐
		      ter,    the    shell
		      prints an error mes‐
		      sage,  and,  if  not
		      interactive,   exits
		      with a non-zero sta‐
		      tus.
	      -v      Print   shell  input
		      lines  as	 they  are
		      read.
	      -x      After expanding each
		      simple  command, for
		      command,	case  com‐
		      mand,   select  com‐
		      mand, or	arithmetic
		      for command, display
		      the  expanded  value
		      of PS4, followed	by
		      the  command and its
		      expanded	 arguments
		      or  associated  word
		      list.
	      -B      The  shell  performs
		      brace expansion (see
		      Brace	 Expansion
		      above).  This is	on
		      by default.
	      -C      If  set,	bash  does
		      not overwrite an ex‐
		      isting file with the
		      >, >&, and <>  redi‐
		      rection	operators.
		      This may be overrid‐
		      den  when	  creating
		      output  files by us‐
		      ing the  redirection
		      operator	>| instead
		      of >.
	      -E      If set, any trap	on
		      ERR  is inherited by
		      shell	functions,
		      command	 substitu‐
		      tions, and  commands
		      executed	in  a sub‐
		      shell   environment.
		      The ERR trap is nor‐
		      mally  not inherited
		      in such cases.
	      -H      Enable !	style his‐
		      tory   substitution.
		      This option is on by
		      default	when   the
		      shell  is	  interac‐
		      tive.
	      -P      If  set,	the  shell
		      does   not   resolve
		      symbolic	links when
		      executing	  commands
		      such   as	  cd  that
		      change  the  current
		      working	directory.
		      It uses the physical
		      directory	 structure
		      instead.	  By   de‐
		      fault, bash  follows
		      the logical chain of
		      directories     when
		      performing  commands
		      which   change   the
		      current directory.
	      -T      If set, any traps on
		      DEBUG and RETURN are
		      inherited	 by  shell
		      functions,   command
		      substitutions,   and
		      commands executed in
		      a	 subshell environ‐
		      ment.  The DEBUG and
		      RETURN   traps   are
		      normally	not inher‐
		      ited in such cases.
	      --      If no arguments fol‐
		      low   this   option,
		      then  the positional
		      parameters  are  un‐
		      set.  Otherwise, the
		      positional   parame‐
		      ters are set to  the
		      args,  even  if some
		      of them begin with a
		      -.
	      -	      Signal  the  end	of
		      options,	cause  all
		      remaining args to be
		      assigned to the  po‐
		      sitional parameters.
		      The  -x  and  -v op‐
		      tions   are   turned
		      off.   If	 there are
		      no args,	the  posi‐
		      tional	parameters
		      remain unchanged.

	      The options are off  by  de‐
	      fault    unless	 otherwise
	      noted.  Using + rather  than
	      - causes these options to be
	      turned off.  The options can
	      also  be	specified as argu‐
	      ments to	an  invocation	of
	      the  shell.  The current set
	      of options may be	 found	in
	      $-.   The	 return	 status is
	      always true  unless  an  in‐
	      valid option is encountered.

       shift [n]
	      The   positional	parameters
	      from n+1 ... are renamed	to
	      $1  ....	 Parameters repre‐
	      sented  by  the  numbers	$#
	      down to $#-n+1 are unset.	 n
	      must  be a non-negative num‐
	      ber less than  or	 equal	to
	      $#.   If	n is 0, no parame‐
	      ters are changed.	 If  n	is
	      not  given, it is assumed to
	      be 1.  If n is greater  than
	      $#,  the	positional parame‐
	      ters are not  changed.   The
	      return   status  is  greater
	      than zero if  n  is  greater
	      than  $#	or less than zero;
	      otherwise 0.

       shopt [-pqsu] [-o] [optname ...]
	      Toggle the  values  of  set‐
	      tings  controlling  optional
	      shell  behavior.	 The  set‐
	      tings  can  be  either those
	      listed below, or, if the	-o
	      option is used, those avail‐
	      able  with  the -o option to
	      the  set	builtin	  command.
	      With no options, or with the
	      -p  option,  a  list  of all
	      settable	options	 is   dis‐
	      played,  with  an indication
	      of whether or  not  each	is
	      set;  if	optnames  are sup‐
	      plied,  the  output  is  re‐
	      stricted	to  those options.
	      The -p option causes  output
	      to  be  displayed	 in a form
	      that may be reused as input.
	      Other options have the  fol‐
	      lowing meanings:
	      -s     Enable   (set)   each
		     optname.
	      -u     Disable (unset)  each
		     optname.
	      -q     Suppresses	    normal
		     output (quiet  mode);
		     the return status in‐
		     dicates  whether  the
		     optname is set or un‐
		     set.    If	  multiple
		     optname arguments are
		     given  with  -q,  the
		     return status is zero
		     if all  optnames  are
		     enabled;	  non-zero
		     otherwise.
	      -o     Restricts the  values
		     of	  optname   to	be
		     those defined for the
		     -o option to the  set
		     builtin.

	      If  either  -s or -u is used
	      with no  optname	arguments,
	      shopt  shows  only those op‐
	      tions which are set  or  un‐
	      set,  respectively.   Unless
	      otherwise noted,	the  shopt
	      options are disabled (unset)
	      by default.

	      The return status when list‐
	      ing  options  is zero if all
	      optnames are  enabled,  non-
	      zero  otherwise.	 When set‐
	      ting or  unsetting  options,
	      the  return  status  is zero
	      unless an optname is  not	 a
	      valid shell option.

	      The  list	 of  shopt options
	      is:

	      assoc_expand_once
		      If  set,	the  shell
		      suppresses  multiple
		      evaluation of  asso‐
		      ciative  array  sub‐
		      scripts	    during
		      arithmetic   expres‐
		      sion     evaluation,
		      while	 executing
		      builtins	that   can
		      perform variable as‐
		      signments, and while
		      executing	  builtins
		      that  perform  array
		      dereferencing.
	      autocd  If  set,	a  command
		      name  that  is   the
		      name  of a directory
		      is executed as if it
		      were the argument to
		      the   cd	  command.
		      This  option is only
		      used by  interactive
		      shells.
	      cdable_vars
		      If  set, an argument
		      to  the  cd  builtin
		      command  that is not
		      a directory  is  as‐
		      sumed to be the name
		      of  a variable whose
		      value is the  direc‐
		      tory to change to.
	      cdspell If set, minor errors
		      in the spelling of a
		      directory	 component
		      in a cd command will
		      be  corrected.   The
		      errors  checked  for
		      are transposed char‐
		      acters,  a   missing
		      character,  and  one
		      character too  many.
		      If  a  correction is
		      found, the corrected
		      filename is printed,
		      and the command pro‐
		      ceeds.  This  option
		      is  only used by in‐
		      teractive shells.
	      checkhash
		      If set, bash  checks
		      that a command found
		      in  the  hash  table
		      exists before trying
		      to execute it.  If a
		      hashed  command	no
		      longer   exists,	 a
		      normal  path  search
		      is performed.
	      checkjobs
		      If  set,	bash lists
		      the  status  of  any
		      stopped  and running
		      jobs before  exiting
		      an       interactive
		      shell.  If any  jobs
		      are   running,  this
		      causes the  exit	to
		      be  deferred until a
		      second exit  is  at‐
		      tempted  without	an
		      intervening  command
		      (see   JOB   CONTROL
		      above).	The  shell
		      always postpones ex‐
		      iting  if	 any  jobs
		      are stopped.
	      checkwinsize
		      If set, bash  checks
		      the  window size af‐
		      ter  each	  external
		      (non-builtin)   com‐
		      mand and, if  neces‐
		      sary,   updates  the
		      values of LINES  and
		      COLUMNS.	 This  op‐
		      tion is  enabled	by
		      default.
	      cmdhist If   set,	 bash  at‐
		      tempts to	 save  all
		      lines of a multiple-
		      line  command in the
		      same history  entry.
		      This allows easy re-
		      editing	of  multi-
		      line commands.  This
		      option is enabled by
		      default,	but   only
		      has   an	effect	if
		      command  history	is
		      enabled,	  as   de‐
		      scribed above  under
		      HISTORY.
	      compat31
	      compat32
	      compat40
	      compat41
	      compat42
	      compat43
	      compat44
	      compat50
		      These   control  as‐
		      pects of the shell's
		      compatibility   mode
		      (see  SHELL COMPATI‐
		      BILITY MODE below).

	      complete_fullquote
		      If set, bash  quotes
		      all  shell metachar‐
		      acters in	 filenames
		      and  directory names
		      when performing com‐
		      pletion.	  If   not
		      set,   bash  removes
		      metacharacters  such
		      as  the  dollar sign
		      from  the	  set	of
		      characters that will
		      be  quoted  in  com‐
		      pleted	 filenames
		      when these metachar‐
		      acters   appear	in
		      shell variable  ref‐
		      erences  in words to
		      be completed.   This
		      means   that  dollar
		      signs  in	  variable
		      names that expand to
		      directories will not
		      be  quoted; however,
		      any dollar signs ap‐
		      pearing in filenames
		      will not be  quoted,
		      either.  This is ac‐
		      tive  only when bash
		      is using backslashes
		      to  quote	 completed
		      filenames.      This
		      variable is  set	by
		      default,	 which	is
		      the default bash be‐
		      havior  in  versions
		      through 4.2.

	      direxpand
		      If   set,	 bash  re‐
		      places	 directory
		      names  with  the re‐
		      sults of word expan‐
		      sion when performing
		      filename completion.
		      This   changes   the
		      contents	  of   the
		      readline	   editing
		      buffer.  If not set,
		      bash   attempts	to
		      preserve	what   the
		      user typed.

	      dirspell
		      If   set,	 bash  at‐
		      tempts spelling cor‐
		      rection on directory
		      names  during   word
		      completion   if  the
		      directory name  ini‐
		      tially supplied does
		      not exist.

	      dotglob If   set,	 bash  in‐
		      cludes filenames be‐
		      ginning with  a  `.'
		      in  the  results	of
		      pathname	expansion.
		      The  filenames ``.''
		      and ``..''  must al‐
		      ways be matched  ex‐
		      plicitly,	  even	if
		      dotglob is set.

	      execfail
		      If set, a non-inter‐
		      active  shell   will
		      not  exit if it can‐
		      not execute the file
		      specified as an  ar‐
		      gument  to  the exec
		      builtin command.	An
		      interactive    shell
		      does   not  exit	if
		      exec fails.

	      expand_aliases
		      If set, aliases  are
		      expanded	  as   de‐
		      scribed above  under
		      ALIASES.	 This  op‐
		      tion is  enabled	by
		      default for interac‐
		      tive shells.

	      extdebug
		      If  set at shell in‐
		      vocation,	 or  in	 a
		      shell  startup file,
		      arrange  to  execute
		      the debugger profile
		      before   the   shell
		      starts, identical to
		      the  --debugger  op‐
		      tion.   If set after
		      invocation, behavior
		      intended for use	by
		      debuggers	  is   en‐
		      abled:

		      1.     The -F option
			     to	 the   de‐
			     clare builtin
			     displays  the
			     source   file
			     name and line
			     number corre‐
			     sponding	to
			     each function
			     name supplied
			     as	 an  argu‐
			     ment.

		      2.     If	 the  com‐
			     mand  run	by
			     the     DEBUG
			     trap  returns
			     a	  non-zero
			     value,    the
			     next  command
			     is	   skipped
			     and  not exe‐
			     cuted.

		      3.     If	 the  com‐
			     mand  run	by
			     the     DEBUG
			     trap  returns
			     a value of 2,
			     and the shell
			     is	 executing
			     in	 a subrou‐
			     tine (a shell
			     function or a
			     shell  script
			     executed	by
			     the   .	or
			     source
			     builtins),
			     the     shell
			     simulates	 a
			     call  to  re‐
			     turn.

		      4.     BASH_ARGC and
			     BASH_ARGV are
			     updated	as
			     described	in
			     their     de‐
			     scriptions
			     above).

		      5.     Function
			     tracing	is
			     enabled: com‐
			     mand  substi‐
			     tution, shell
			     functions,
			     and subshells
			     invoked  with
			     (	command	 )
			     inherit   the
			     DEBUG and RE‐
			     TURN traps.

		      6.     Error tracing
			     is	  enabled:
			     command  sub‐
			     stitution,
			     shell   func‐
			     tions,    and
			     subshells in‐
			     voked with	 (
			     command ) in‐
			     herit the ERR
			     trap.

	      extglob If set, the extended
		      pattern	  matching
		      features	 described
		      above under Pathname
		      Expansion	  are  en‐
		      abled.

	      extquote
		      If  set,	 $'string'
		      and  $"string" quot‐
		      ing   is	 performed
		      within  ${parameter}
		      expansions  enclosed
		      in   double  quotes.
		      This option  is  en‐
		      abled by default.

	      failglob
		      If   set,	  patterns
		      which fail to  match
		      filenames	    during
		      pathname	 expansion
		      result  in an expan‐
		      sion error.

	      force_fignore
		      If set, the suffixes
		      specified	  by   the
		      FIGNORE  shell vari‐
		      able cause words	to
		      be ignored when per‐
		      forming word comple‐
		      tion even if the ig‐
		      nored  words are the
		      only  possible  com‐
		      pletions.	 See SHELL
		      VARIABLES	 above for
		      a	  description	of
		      FIGNORE.	 This  op‐
		      tion is  enabled	by
		      default.

	      globasciiranges
		      If  set,	range  ex‐
		      pressions	 used	in
		      pattern	  matching
		      bracket  expressions
		      (see  Pattern Match‐
		      ing above) behave as
		      if  in  the   tradi‐
		      tional C locale when
		      performing   compar‐
		      isons.  That is, the
		      current	  locale's
		      collating	  sequence
		      is  not  taken  into
		      account,	so  b will
		      not collate  between
		      A	 and B, and upper-
		      case and	lower-case
		      ASCII	characters
		      will   collate   to‐
		      gether.

	      globskipdots
		      If set, pathname ex‐
		      pansion  will  never
		      match the	 filenames
		      ``.''   and  ``..'',
		      even if the  pattern
		      begins with a ``.''.
		      This  option  is en‐
		      abled by default.

	      globstar
		      If set, the  pattern
		      **  used	in a path‐
		      name expansion  con‐
		      text  will match all
		      files  and  zero	or
		      more directories and
		      subdirectories.	If
		      the pattern is  fol‐
		      lowed  by	 a /, only
		      directories and sub‐
		      directories match.

	      gnu_errfmt
		      If set, shell  error
		      messages are written
		      in  the standard GNU
		      error  message  for‐
		      mat.

	      histappend
		      If  set, the history
		      list is appended	to
		      the  file	 named	by
		      the  value  of   the
		      HISTFILE	  variable
		      when the	shell  ex‐
		      its,   rather   than
		      overwriting      the
		      file.

	      histreedit
		      If set, and readline
		      is   being  used,	 a
		      user  is	given  the
		      opportunity  to  re-
		      edit a  failed  his‐
		      tory substitution.

	      histverify
		      If set, and readline
		      is  being	 used, the
		      results  of  history
		      substitution are not
		      immediately   passed
		      to the shell parser.
		      Instead, the result‐
		      ing line	is  loaded
		      into   the  readline
		      editing buffer,  al‐
		      lowing further modi‐
		      fication.

	      hostcomplete
		      If set, and readline
		      is  being used, bash
		      will attempt to per‐
		      form  hostname  com‐
		      pletion  when a word
		      containing  a  @	is
		      being completed (see
		      Completing     under
		      READLINE	   above).
		      This  is	enabled by
		      default.

	      huponexit
		      If  set,	bash  will
		      send  SIGHUP  to all
		      jobs when an  inter‐
		      active  login  shell
		      exits.

	      inherit_errexit
		      If set, command sub‐
		      stitution	  inherits
		      the value of the er‐
		      rexit   option,  in‐
		      stead  of	 unsetting
		      it  in  the subshell
		      environment.    This
		      option   is  enabled
		      when posix  mode	is
		      enabled.

	      interactive_comments
		      If set, allow a word
		      beginning	 with # to
		      cause that word  and
		      all  remaining char‐
		      acters on that  line
		      to  be ignored in an
		      interactive    shell
		      (see	  COMMENTS
		      above).  This option
		      is  enabled  by  de‐
		      fault.

	      lastpipe
		      If set, and job con‐
		      trol  is not active,
		      the shell	 runs  the
		      last  command  of	 a
		      pipeline	not   exe‐
		      cuted  in	 the back‐
		      ground in	 the  cur‐
		      rent  shell environ‐
		      ment.

	      lithist If set, and the cmd‐
		      hist option  is  en‐
		      abled,	multi-line
		      commands	are  saved
		      to  the history with
		      embedded	  newlines
		      rather   than  using
		      semicolon separators
		      where possible.

	      localvar_inherit
		      If set, local  vari‐
		      ables   inherit  the
		      value and attributes
		      of a variable of the
		      same name	 that  ex‐
		      ists  at	a previous
		      scope before any new
		      value  is	 assigned.
		      The    nameref   at‐
		      tribute is  not  in‐
		      herited.

	      localvar_unset
		      If  set, calling un‐
		      set on  local  vari‐
		      ables   in  previous
		      function	    scopes
		      marks them so subse‐
		      quent  lookups  find
		      them   unset   until
		      that   function  re‐
		      turns. This is iden‐
		      tical to the  behav‐
		      ior of unsetting lo‐
		      cal variables at the
		      current	  function
		      scope.

	      login_shell
		      The shell sets  this
		      option   if   it	is
		      started as  a  login
		      shell  (see  INVOCA‐
		      TION  above).    The
		      value   may  not	be
		      changed.

	      mailwarn
		      If set, and  a  file
		      that  bash is check‐
		      ing  for	mail   has
		      been  accessed since
		      the last time it was
		      checked, the message
		      ``The mail in  mail‐
		      file has been read''
		      is displayed.

	      no_empty_cmd_completion
		      If set, and readline
		      is  being used, bash
		      will not attempt	to
		      search  the PATH for
		      possible completions
		      when  completion	is
		      attempted	   on	an
		      empty line.

	      nocaseglob
		      If set, bash matches
		      filenames	   in	 a
		      case-insensitive
		      fashion	when  per‐
		      forming pathname ex‐
		      pansion  (see  Path‐
		      name	 Expansion
		      above).

	      nocasematch
		      If set, bash matches
		      patterns	  in	 a
		      case-insensitive
		      fashion	when  per‐
		      forming	  matching
		      while executing case
		      or   [[  conditional
		      commands, when  per‐
		      forming pattern sub‐
		      stitution	 word  ex‐
		      pansions,	 or   when
		      filtering	  possible
		      completions as  part
		      of programmable com‐
		      pletion.

	      noexpand_translation
		      If   set,	 bash  en‐
		      closes  the   trans‐
		      lated   results	of
		      $"..."  quoting	in
		      single   quotes  in‐
		      stead   of    double
		      quotes.	  If   the
		      string is not trans‐
		      lated, this  has	no
		      effect.

	      nullglob
		      If  set, bash allows
		      patterns which match
		      no files (see  Path‐
		      name	 Expansion
		      above) to expand	to
		      a	   null	   string,
		      rather  than   them‐
		      selves.

	      patsub_replacement
		      If set, bash expands
		      occurrences  of & in
		      the      replacement
		      string   of  pattern
		      substitution to  the
		      text  matched by the
		      pattern,	 as    de‐
		      scribed  under Para‐
		      meter	 Expansion
		      above.   This option
		      is  enabled  by  de‐
		      fault.

	      progcomp
		      If set, the program‐
		      mable completion fa‐
		      cilities	(see  Pro‐
		      grammable Completion
		      above) are  enabled.
		      This  option  is en‐
		      abled by default.

	      progcomp_alias
		      If set, and program‐
		      mable completion	is
		      enabled, bash treats
		      a	 command name that
		      doesn't	have   any
		      completions   as	 a
		      possible	alias  and
		      attempts	alias  ex‐
		      pansion. If  it  has
		      an  alias,  bash at‐
		      tempts  programmable
		      completion using the
		      command word result‐
		      ing   from  the  ex‐
		      panded alias.

	      promptvars
		      If    set,    prompt
		      strings  undergo pa‐
		      rameter	expansion,
		      command	 substitu‐
		      tion, arithmetic ex‐
		      pansion,	and  quote
		      removal  after being
		      expanded	 as    de‐
		      scribed in PROMPTING
		      above.   This option
		      is  enabled  by  de‐
		      fault.

	      restricted_shell
		      The  shell sets this
		      option  if   it	is
		      started	 in    re‐
		      stricted	mode  (see
		      RESTRICTED SHELL be‐
		      low).  The value may
		      not    be	  changed.
		      This  is	not  reset
		      when   the   startup
		      files are	 executed,
		      allowing the startup
		      files   to  discover
		      whether  or  not	 a
		      shell is restricted.

	      shift_verbose
		      If  set,	the  shift
		      builtin  prints	an
		      error  message  when
		      the shift count  ex‐
		      ceeds  the number of
		      positional   parame‐
		      ters.

	      sourcepath
		      If    set,   the	 .
		      (source)	   builtin
		      uses  the	 value	of
		      PATH to find the di‐
		      rectory	containing
		      the file supplied as
		      an  argument.   This
		      option is enabled by
		      default.

	      varredir_close
		      If  set,	the  shell
		      automatically closes
		      file descriptors as‐
		      signed   using   the
		      {varname}	  redirec‐
		      tion   syntax   (see
		      REDIRECTION   above)
		      instead  of  leaving
		      them open	 when  the
		      command completes.

	      xpg_echo
		      If   set,	 the  echo
		      builtin	   expands
		      backslash-escape se‐
		      quences by default.

       suspend [-f]
	      Suspend	the  execution	of
	      this shell until it receives
	      a SIGCONT signal.	  A  login
	      shell,  or  a  shell without
	      job control enabled,  cannot
	      be  suspended; the -f option
	      can be used to override this
	      and  force  the  suspension.
	      The  return  status is 0 un‐
	      less the shell  is  a  login
	      shell  or job control is not
	      enabled and -f is	 not  sup‐
	      plied.

       test expr
       [ expr ]
	      Return  a status of 0 (true)
	      or 1  (false)  depending	on
	      the evaluation of the condi‐
	      tional	expression   expr.
	      Each  operator  and  operand
	      must be a separate argument.
	      Expressions  are composed of
	      the   primaries	 described
	      above  under CONDITIONAL EX‐
	      PRESSIONS.   test	 does  not
	      accept any options, nor does
	      it  accept and ignore an ar‐
	      gument of --  as	signifying
	      the end of options.

	      Expressions  may be combined
	      using the	 following  opera‐
	      tors,  listed  in decreasing
	      order  of	 precedence.   The
	      evaluation  depends  on  the
	      number of arguments; see be‐
	      low.  Operator precedence is
	      used when there are five	or
	      more arguments.
	      ! expr True   if	 expr	is
		     false.
	      ( expr )
		     Returns the value	of
		     expr.   This  may	be
		     used to override  the
		     normal  precedence of
		     operators.
	      expr1 -a expr2
		     True  if  both  expr1
		     and expr2 are true.
	      expr1 -o expr2
		     True  if either expr1
		     or expr2 is true.

	      test and [  evaluate  condi‐
	      tional  expressions  using a
	      set of rules  based  on  the
	      number of arguments.

	      0 arguments
		     The   expression	is
		     false.
	      1 argument
		     The   expression	is
		     true  if  and only if
		     the argument  is  not
		     null.
	      2 arguments
		     If the first argument
		     is	 !, the expression
		     is true if	 and  only
		     if	 the  second argu‐
		     ment is null.  If the
		     first argument is one
		     of the  unary  condi‐
		     tional	 operators
		     listed  above   under
		     CONDITIONAL   EXPRES‐
		     SIONS, the expression
		     is true if the  unary
		     test is true.  If the
		     first argument is not
		     a	valid unary condi‐
		     tional operator,  the
		     expression is false.
	      3 arguments
		     The  following condi‐
		     tions are applied	in
		     the order listed.	If
		     the  second  argument
		     is one of the  binary
		     conditional operators
		     listed   above  under
		     CONDITIONAL   EXPRES‐
		     SIONS,  the result of
		     the expression is the
		     result of the  binary
		     test  using the first
		     and  third	 arguments
		     as	 operands.  The -a
		     and -o operators  are
		     considered binary op‐
		     erators   when  there
		     are three	arguments.
		     If the first argument
		     is	 !,  the  value is
		     the negation  of  the
		     two-argument test us‐
		     ing  the  second  and
		     third arguments.	If
		     the first argument is
		     exactly   (  and  the
		     third argument is ex‐
		     actly ),  the  result
		     is	 the  one-argument
		     test  of  the  second
		     argument.	Otherwise,
		     the   expression	is
		     false.
	      4 arguments
		     The following  condi‐
		     tions  are applied in
		     the order listed.	If
		     the first argument is
		     !, the result is  the
		     negation	 of    the
		     three-argument    ex‐
		     pression  composed of
		     the  remaining  argu‐
		     ments.  the two-argu‐
		     ment  test	 using the
		     second and third  ar‐
		     guments.	  If   the
		     first argument is ex‐
		     actly   (	 and   the
		     fourth   argument	is
		     exactly ), the result
		     is	 the  two-argument
		     test  of  the  second
		     and third	arguments.
		     Otherwise,	  the  ex‐
		     pression  is   parsed
		     and evaluated accord‐
		     ing to precedence us‐
		     ing  the rules listed
		     above.
	      5 or more arguments
		     The   expression	is
		     parsed  and evaluated
		     according	to  prece‐
		     dence using the rules
		     listed above.

	      When  used  with	test or [,
	      the < and >  operators  sort
	      lexicographically	     using
	      ASCII ordering.

       times  Print the	 accumulated  user
	      and  system  times  for  the
	      shell and for processes  run
	      from  the shell.	The return
	      status is 0.

       trap [-lp] [[arg] sigspec ...]
	      The command  arg	is  to	be
	      read  and	 executed when the
	      shell   receives	 signal(s)
	      sigspec.	 If  arg is absent
	      (and  there  is	a   single
	      sigspec)	or  -, each speci‐
	      fied signal is reset to  its
	      original	 disposition  (the
	      value it had  upon  entrance
	      to  the  shell).	 If arg is
	      the null string  the  signal
	      specified by each sigspec is
	      ignored  by the shell and by
	      the commands it invokes.	If
	      arg is not  present  and	-p
	      has  been supplied, then the
	      trap   commands	associated
	      with  each  sigspec are dis‐
	      played.  If no arguments are
	      supplied or if  only  -p	is
	      given,  trap prints the list
	      of commands associated  with
	      each  signal.  The -l option
	      causes the shell to print	 a
	      list  of	signal	names  and
	      their corresponding numbers.
	      Each  sigspec  is	 either	 a
	      signal name defined in <sig‐
	      nal.h>,  or a signal number.
	      Signal names are case insen‐
	      sitive and the SIG prefix is
	      optional.

	      If a sigspec is EXIT (0) the
	      command arg is  executed	on
	      exit  from  the shell.  If a
	      sigspec is DEBUG,	 the  com‐
	      mand  arg is executed before
	      every  simple  command,  for
	      command,	case  command, se‐
	      lect command,  every  arith‐
	      metic  for  command, and be‐
	      fore the first command  exe‐
	      cutes  in	 a  shell function
	      (see SHELL  GRAMMAR  above).
	      Refer  to the description of
	      the extdebug option  to  the
	      shopt builtin for details of
	      its   effect  on	the  DEBUG
	      trap.  If a sigspec  is  RE‐
	      TURN, the command arg is ex‐
	      ecuted  each  time  a  shell
	      function or  a  script  exe‐
	      cuted  with  the . or source
	      builtins finishes executing.

	      If a  sigspec  is	 ERR,  the
	      command	arg   is  executed
	      whenever a  pipeline  (which
	      may consist of a single sim‐
	      ple  command),  a list, or a
	      compound command	returns	 a
	      non-zero	exit  status, sub‐
	      ject to the following condi‐
	      tions.  The ERR trap is  not
	      executed	if the failed com‐
	      mand is part of the  command
	      list immediately following a
	      while or until keyword, part
	      of  the test in an if state‐
	      ment, part of a command exe‐
	      cuted in a && or || list ex‐
	      cept the	command	 following
	      the final && or ||, any com‐
	      mand  in	a pipeline but the
	      last, or	if  the	 command's
	      return  value  is	 being in‐
	      verted using !.	These  are
	      the  same	 conditions obeyed
	      by the errexit (-e) option.

	      Signals ignored  upon  entry
	      to   the	 shell	cannot	be
	      trapped or  reset.   Trapped
	      signals  that  are not being
	      ignored are reset	 to  their
	      original	values	in  a sub‐
	      shell or	subshell  environ‐
	      ment  when  one  is created.
	      The return status	 is  false
	      if  any  sigspec is invalid;
	      otherwise trap returns true.

       type [-aftpP] name [name ...]
	      With  no	options,  indicate
	      how  each	 name would be in‐
	      terpreted if used as a  com‐
	      mand name.  If the -t option
	      is   used,   type	 prints	 a
	      string  which  is	  one	of
	      alias,   keyword,	 function,
	      builtin, or file if name	is
	      an   alias,  shell  reserved
	      word, function, builtin,	or
	      disk file, respectively.	If
	      the  name is not found, then
	      nothing is printed,  and	an
	      exit  status of false is re‐
	      turned.  If the -p option is
	      used,  type  either  returns
	      the  name	 of  the disk file
	      that would  be  executed	if
	      name  were  specified  as	 a
	      command name, or nothing	if
	      ``type  -t  name'' would not
	      return file.  The -P  option
	      forces  a	 PATH  search  for
	      each name, even if ``type -t
	      name''  would   not   return
	      file.    If   a  command	is
	      hashed, -p and -P print  the
	      hashed  value,  which is not
	      necessarily  the	file  that
	      appears  first  in PATH.	If
	      the -a option is used,  type
	      prints  all  of  the  places
	      that contain  an	executable
	      named  name.   This includes
	      aliases  and  functions,	if
	      and only if the -p option is
	      not also used.  The table of
	      hashed  commands is not con‐
	      sulted when using	 -a.   The
	      -f  option  suppresses shell
	      function lookup, as with the
	      command builtin.	 type  re‐
	      turns true if all of the ar‐
	      guments  are found, false if
	      any are not found.

       ulimit [-HS] -a
       ulimit [-HS] [-bcdefiklmnpqrstuvx‐
       PRT [limit]]
	      Provides	control	 over  the
	      resources	 available  to the
	      shell   and   to	 processes
	      started  by  it,	on systems
	      that  allow  such	  control.
	      The  -H and -S options spec‐
	      ify that the  hard  or  soft
	      limit  is	 set for the given
	      resource.	 A hard limit can‐
	      not be increased by  a  non-
	      root  user once it is set; a
	      soft limit may be	 increased
	      up  to the value of the hard
	      limit.  If neither -H nor -S
	      is specified, both the  soft
	      and  hard	 limits	 are  set.
	      The value of limit can be	 a
	      number in the unit specified
	      for  the	resource or one of
	      the  special  values   hard,
	      soft,  or	 unlimited,  which
	      stand for the  current  hard
	      limit,   the   current  soft
	      limit, and no limit, respec‐
	      tively.  If limit	 is  omit‐
	      ted,  the	 current  value of
	      the soft limit  of  the  re‐
	      source  is  printed,  unless
	      the  -H  option  is   given.
	      When  more than one resource
	      is specified, the limit name
	      and  unit,  if  appropriate,
	      are   printed   before   the
	      value.   Other  options  are
	      interpreted as follows:
	      -a     All   current  limits
		     are reported; no lim‐
		     its are set
	      -b     The  maximum   socket
		     buffer size
	      -c     The  maximum  size of
		     core files created
	      -d     The maximum size of a
		     process's	data  seg‐
		     ment
	      -e     The  maximum schedul‐
		     ing priority ("nice")
	      -f     The maximum  size	of
		     files  written by the
		     shell and	its  chil‐
		     dren
	      -i     The maximum number of
		     pending signals
	      -k     The maximum number of
		     kqueues  that  may be
		     allocated
	      -l     The maximum size that
		     may  be  locked  into
		     memory
	      -m     The  maximum resident
		     set size  (many  sys‐
		     tems   do	not  honor
		     this limit)
	      -n     The maximum number of
		     open file descriptors
		     (most systems do  not
		     allow  this  value to
		     be set)
	      -p     The  pipe	 size	in
		     512-byte blocks (this
		     may not be set)
	      -q     The maximum number of
		     bytes  in	POSIX mes‐
		     sage queues
	      -r     The maximum real-time
		     scheduling priority
	      -s     The   maximum   stack
		     size
	      -t     The maximum amount of
		     cpu time in seconds
	      -u     The maximum number of
		     processes	 available
		     to a single user
	      -v     The maximum amount of
		     virtual memory avail‐
		     able  to  the   shell
		     and, on some systems,
		     to its children
	      -x     The maximum number of
		     file locks
	      -P     The maximum number of
		     pseudoterminals
	      -R     The  maximum  time	 a
		     real-time process can
		     run before	 blocking,
		     in microseconds
	      -T     The maximum number of
		     threads

	      If  limit	 is given, and the
	      -a option is not used, limit
	      is  the  new  value  of  the
	      specified	 resource.   If no
	      option is given, then -f	is
	      assumed.	  Values   are	in
	      1024-byte increments, except
	      for -t, which is in seconds;
	      -R, which	 is  in	 microsec‐
	      onds;  -p, which is in units
	      of 512-byte blocks; -P,  -T,
	      -b,  -k,	-n,  and -u, which
	      are  unscaled  values;  and,
	      when  in	posix mode, -c and
	      -f, which	 are  in  512-byte
	      increments.  The return sta‐
	      tus  is  0 unless an invalid
	      option or argument  is  sup‐
	      plied,  or  an  error occurs
	      while setting a new limit.

       umask [-p] [-S] [mode]
	      The user file-creation  mask
	      is set to mode.  If mode be‐
	      gins with a digit, it is in‐
	      terpreted	 as  an octal num‐
	      ber; otherwise it is  inter‐
	      preted  as  a  symbolic mode
	      mask  similar  to	 that  ac‐
	      cepted by chmod(1).  If mode
	      is   omitted,   the  current
	      value   of   the	 mask	is
	      printed.	  The	-S  option
	      causes  the   mask   to	be
	      printed  in  symbolic  form;
	      the default output is an oc‐
	      tal number.  If the  -p  op‐
	      tion  is	supplied, and mode
	      is omitted, the output is in
	      a form that may be reused as
	      input.  The return status is
	      0 if the mode  was  success‐
	      fully  changed or if no mode
	      argument was  supplied,  and
	      false otherwise.

       unalias [-a] [name ...]
	      Remove  each  name  from the
	      list of defined aliases.	If
	      -a is  supplied,	all  alias
	      definitions   are	  removed.
	      The return value is true un‐
	      less a supplied name is  not
	      a defined alias.

       unset [-fv] [-n] [name ...]
	      For  each	 name,	remove the
	      corresponding  variable	or
	      function.	  If the -v option
	      is given, each  name  refers
	      to  a  shell  variable,  and
	      that  variable  is  removed.
	      Read-only	 variables may not
	      be unset.	 If -f	is  speci‐
	      fied,  each name refers to a
	      shell  function,	 and   the
	      function	definition  is re‐
	      moved.  If the -n option	is
	      supplied,	  and  name  is	 a
	      variable	with  the  nameref
	      attribute,  name will be un‐
	      set rather than the variable
	      it references.   -n  has	no
	      effect  if  the -f option is
	      supplied.	 If no options are
	      supplied, each  name  refers
	      to  a  variable; if there is
	      no variable by that name,	 a
	      function	with that name, if
	      any, is unset.   Each  unset
	      variable	or function is re‐
	      moved from  the  environment
	      passed  to  subsequent  com‐
	      mands.	 If	any	of
	      BASH_ALIASES,    BASH_ARGV0,
	      BASH_CMDS,     BASH_COMMAND,
	      BASH_SUBSHELL,	  BASHPID,
	      COMP_WORDBREAKS,	 DIRSTACK,
	      EPOCHREALTIME, EPOCHSECONDS,
	      FUNCNAME,	 GROUPS,  HISTCMD,
	      LINENO, RANDOM, SECONDS,	or
	      SRANDOM are unset, they lose
	      their   special  properties,
	      even  if	they  are   subse‐
	      quently	reset.	 The  exit
	      status is true unless a name
	      is readonly or  may  not	be
	      unset.

       wait [-fn] [-p varname] [id ...]
	      Wait   for   each	 specified
	      child process and return its
	      termination status.  Each id
	      may be a process ID or a job
	      specification; if a job spec
	      is given, all  processes	in
	      that   job's   pipeline  are
	      waited for.  If  id  is  not
	      given,  wait  waits  for all
	      running background jobs  and
	      the   last-executed  process
	      substitution, if its process
	      id is the same  as  $!,  and
	      the  return  status is zero.
	      If the  -n  option  is  sup‐
	      plied, wait waits for a sin‐
	      gle job from the list of ids
	      or,  if no ids are supplied,
	      any job, to complete and re‐
	      turns its exit  status.	If
	      none  of	the supplied argu‐
	      ments  is	 a  child  of  the
	      shell,  or  if  no arguments
	      are supplied and	the  shell
	      has  no  unwaited-for  chil‐
	      dren,  the  exit	status	is
	      127.   If	 the  -p option is
	      supplied, the process or job
	      identifier of  the  job  for
	      which the exit status is re‐
	      turned  is  assigned  to the
	      variable	varname	 named	by
	      the  option  argument.   The
	      variable will be unset  ini‐
	      tially,  before  any assign‐
	      ment.  This is  useful  only
	      when  the	 -n option is sup‐
	      plied.  Supplying the -f op‐
	      tion, when  job  control	is
	      enabled, forces wait to wait
	      for  id  to terminate before
	      returning	 its  status,  in‐
	      stead  of	 returning when it
	      changes status.  If id spec‐
	      ifies a non-existent process
	      or job, the return status is
	      127.  If wait is interrupted
	      by a signal, the return sta‐
	      tus  will	 be  greater  than
	      128, as described under SIG‐
	      NALS  above.  Otherwise, the
	      return status  is	 the  exit
	      status  of  the last process
	      or job waited for.

SHELL COMPATIBILITY MODE
       Bash-4.0 introduced the concept	of
       a shell compatibility level, speci‐
       fied  as	 a  set	 of options to the
       shopt builtin ( compat31, compat32,
       compat40,  compat41,  and  so  on).
       There  is only one current compati‐
       bility level -- each option is  mu‐
       tually  exclusive.  The compatibil‐
       ity  level  is  intended	 to  allow
       users  to select behavior from pre‐
       vious versions that is incompatible
       with newer versions while they  mi‐
       grate  scripts  to use current fea‐
       tures and behavior.  It's  intended
       to be a temporary solution.

       This  section  does not mention be‐
       havior that is standard for a  par‐
       ticular version (e.g., setting com‐
       pat32 means that quoting the rhs of
       the regexp matching operator quotes
       special	regexp	characters  in the
       word, which is default behavior	in
       bash-3.2 and subsequent versions).

       If  a  user enables, say, compat32,
       it may affect the behavior of other
       compatibility levels up to and  in‐
       cluding	the  current compatibility
       level.  The idea is that each  com‐
       patibility  level controls behavior
       that changed  in	 that  version	of
       bash,  but  that	 behavior may have
       been present in	earlier	 versions.
       For instance, the change to use lo‐
       cale-based  comparisons with the [[
       command came in bash-4.1, and  ear‐
       lier versions used ASCII-based com‐
       parisons, so enabling compat32 will
       enable  ASCII-based  comparisons as
       well.  That granularity may not	be
       sufficient  for	all uses, and as a
       result users should employ compati‐
       bility levels carefully.	 Read  the
       documentation for a particular fea‐
       ture to find out the current behav‐
       ior.

       Bash-4.3	 introduced  a	new  shell
       variable: BASH_COMPAT.	The  value
       assigned	 to this variable (a deci‐
       mal version number like 4.2, or	an
       integer	corresponding  to the com‐
       patNN option, like  42)	determines
       the compatibility level.

       Starting	 with  bash-4.4,  Bash has
       begun deprecating older compatibil‐
       ity levels.   Eventually,  the  op‐
       tions  will  be removed in favor of
       BASH_COMPAT.

       Bash-5.0 is the final  version  for
       which  there  will be an individual
       shopt option for the previous  ver‐
       sion.  Users should use BASH_COMPAT
       on bash-5.0 and later versions.

       The following table  describes  the
       behavior changes controlled by each
       compatibility  level  setting.  The
       compatNN tag is used  as	 shorthand
       for setting the compatibility level
       to  NN  using  one of the following
       mechanisms.  For versions prior	to
       bash-5.0,  the  compatibility level
       may be set using the  corresponding
       compatNN	   shopt    option.    For
       bash-4.3 and  later  versions,  the
       BASH_COMPAT  variable is preferred,
       and it is required for bash-5.1 and
       later versions.

       compat31
	      •	     quoting  the  rhs	of
		     the [[ command's reg‐
		     exp matching operator
		     (=~)  has	no special
		     effect

       compat32
	      •	     interrupting  a  com‐
		     mand  list such as "a
		     ; b ; c"  causes  the
		     execution of the next
		     command  in  the list
		     (in   bash-4.0    and
		     later  versions,  the
		     shell acts as  if	it
		     received  the  inter‐
		     rupt, so interrupting
		     one command in a list
		     aborts the	 execution
		     of the entire list)

       compat40
	      •	     the < and > operators
		     to	 the [[ command do
		     not consider the cur‐
		     rent locale when com‐
		     paring strings;  they
		     use  ASCII	 ordering.
		     Bash  versions  prior
		     to bash-4.1 use ASCII
		     collation	 and  str‐
		     cmp(3); bash-4.1  and
		     later use the current
		     locale's	 collation
		     sequence	and   str‐
		     coll(3).

       compat41
	      •	     in	 posix	mode, time
		     may  be  followed	by
		     options  and still be
		     recognized as  a  re‐
		     served  word (this is
		     POSIX  interpretation
		     267)
	      •	     in	 posix	mode,  the
		     parser requires  that
		     an	  even	number	of
		     single  quotes  occur
		     in	 the  word portion
		     of	 a   double-quoted
		     parameter	 expansion
		     and treats them  spe‐
		     cially, so that char‐
		     acters   within   the
		     single   quotes   are
		     considered	    quoted
		     (this is POSIX inter‐
		     pretation 221)

       compat42
	      •	     the       replacement
		     string   in   double-
		     quoted  pattern  sub‐
		     stitution	 does  not
		     undergo   quote   re‐
		     moval,  as it does in
		     versions	     after
		     bash-4.2
	      •	     in posix mode, single
		     quotes are considered
		     special  when expand‐
		     ing the word  portion
		     of	  a  double-quoted
		     parameter	 expansion
		     and  can  be  used to
		     quote a closing brace
		     or	  other	   special
		     character	 (this	is
		     part of POSIX  inter‐
		     pretation	 221);	in
		     later versions,  sin‐
		     gle  quotes  are  not
		     special  within  dou‐
		     ble-quoted	 word  ex‐
		     pansions

       compat43
	      •	     the  shell	 does  not
		     print  a warning mes‐
		     sage if an attempt is
		     made to use a  quoted
		     compound	assignment
		     as an argument to de‐
		     clare (e.g.,  declare
		     -a	   foo='(1   2)').
		     Later  versions  warn
		     that  this	 usage	is
		     deprecated
	      •	     word expansion errors
		     are  considered  non-
		     fatal   errors   that
		     cause   the   current
		     command to fail, even
		     in	 posix	mode  (the
		     default  behavior	is
		     to	 make  them  fatal
		     errors that cause the
		     shell to exit)
	      •	     when   executing	 a
		     shell  function,  the
		     loop state (while/un‐
		     til/etc.)	is not re‐
		     set, so break or con‐
		     tinue in  that  func‐
		     tion  will	 break	or
		     continue loops in the
		     calling	  context.
		     Bash-4.4	and  later
		     reset the loop  state
		     to prevent this

       compat44
	      •	     the shell sets up the
		     values	used	by
		     BASH_ARGV	       and
		     BASH_ARGC so they can
		     expand to the shell's
		     positional parameters
		     even  if extended de‐
		     bugging mode  is  not
		     enabled
	      •	     a	subshell  inherits
		     loops from its parent
		     context, so break	or
		     continue  will  cause
		     the subshell to exit.
		     Bash-5.0  and   later
		     reset  the loop state
		     to prevent the exit
	      •	     variable  assignments
		     preceding	  builtins
		     like export and read‐
		     only that set attrib‐
		     utes continue to  af‐
		     fect  variables  with
		     the same name in  the
		     calling   environment
		     even if the shell	is
		     not in posix mode

       compat50
	      •	     Bash-5.1  changed the
		     way $RANDOM is gener‐
		     ated   to	 introduce
		     slightly more random‐
		     ness.  If	the  shell
		     compatibility   level
		     is	  set	to  50	or
		     lower, it reverts	to
		     the    method    from
		     bash-5.0 and previous
		     versions, so  seeding
		     the   random   number
		     generator by  assign‐
		     ing a value to RANDOM
		     will produce the same
		     sequence	  as	in
		     bash-5.0
	      •	     If the  command  hash
		     table  is empty, bash
		     versions	prior	to
		     bash-5.1  printed	an
		     informational message
		     to that effect,  even
		     when producing output
		     that can be reused as
		     input.  Bash-5.1 sup‐
		     presses that  message
		     when the -l option is
		     supplied.

       compat51
	      •	     The   unset   builtin
		     treats  attempts	to
		     unset    array   sub‐
		     scripts @ and *  dif‐
		     ferently depending on
		     whether  the array is
		     indexed  or  associa‐
		     tive, and differently
		     than in previous ver‐
		     sions.

RESTRICTED SHELL
       If  bash	 is  started with the name
       rbash, or the -r option is supplied
       at invocation,  the  shell  becomes
       restricted.   A restricted shell is
       used to set up an environment  more
       controlled than the standard shell.
       It behaves identically to bash with
       the  exception  that  the following
       are disallowed or not performed:

       •      changing directories with cd

       •      setting  or  unsetting   the
	      values of SHELL, PATH, HIST‐
	      FILE, ENV, or BASH_ENV

       •      specifying   command   names
	      containing /

       •      specifying a  filename  con‐
	      taining  a  / as an argument
	      to the .	builtin command

       •      specifying a  filename  con‐
	      taining  a slash as an argu‐
	      ment to the history  builtin
	      command

       •      specifying  a  filename con‐
	      taining a slash as an  argu‐
	      ment to the -p option to the
	      hash builtin command

       •      importing	 function  defini‐
	      tions from the  shell  envi‐
	      ronment at startup

       •      parsing  the  value of SHEL‐
	      LOPTS from the  shell  envi‐
	      ronment at startup

       •      redirecting output using the
	      >,  >|,  <>,  >&, &>, and >>
	      redirection operators

       •      using the exec builtin  com‐
	      mand  to	replace	 the shell
	      with another command

       •      adding or	 deleting  builtin
	      commands	with the -f and -d
	      options	to   the    enable
	      builtin command

       •      using   the  enable  builtin
	      command to  enable  disabled
	      shell builtins

       •      specifying  the -p option to
	      the command builtin command

       •      turning off restricted  mode
	      with  set +r or shopt -u re‐
	      stricted_shell.

       These restrictions are enforced af‐
       ter any startup files are read.

       When a command that is found to	be
       a  shell	 script	 is  executed (see
       COMMAND	EXECUTION  above),   rbash
       turns  off  any restrictions in the
       shell  spawned	to   execute   the
       script.

SEE ALSO
       Bash Reference Manual, Brian Fox
       and Chet Ramey
       The Gnu Readline Library, Brian Fox
       and Chet Ramey
       The Gnu History Library, Brian Fox
       and Chet Ramey
       Portable Operating System Interface
       (POSIX) Part 2: Shell and Utili‐
       ties, IEEE --
	      http://pubs.open‐
	      group.org/on‐
	      linepubs/9699919799/
       http://tiswww.case.edu/~chet/bash/POSIX
       -- a description of posix mode
       sh(1), ksh(1), csh(1)
       emacs(1), vi(1)
       readline(3)

FILES
       /bin/bash
	      The bash executable
       /etc/profile
	      The  systemwide  initializa‐
	      tion file, executed for  lo‐
	      gin shells
       /etc/bash.bashrc
	      The  systemwide per-interac‐
	      tive-shell startup file
       /etc/bash.bash.logout
	      The systemwide  login  shell
	      cleanup  file, executed when
	      a login shell exits
       ~/.bash_profile
	      The personal  initialization
	      file,   executed	for  login
	      shells
       ~/.bashrc
	      The individual  per-interac‐
	      tive-shell startup file
       ~/.bash_logout
	      The  individual  login shell
	      cleanup file, executed  when
	      a login shell exits
       ~/.bash_history
	      The  default  value of HIST‐
	      FILE, the file in which bash
	      saves the command history
       ~/.inputrc
	      Individual readline initial‐
	      ization file

AUTHORS
       Brian Fox, Free Software Foundation
       bfox@gnu.org

       Chet Ramey,  Case  Western  Reserve
       University
       chet.ramey@case.edu

BUG REPORTS
       If  you	find  a	 bug  in bash, you
       should report it.  But  first,  you
       should  make sure that it really is
       a bug, and that it appears  in  the
       latest version of bash.	The latest
       version	is  always  available from
       ftp://ftp.gnu.org/pub/gnu/bash/ and
       http://git.savan‐
       nah.gnu.org/cgit/bash.git/snap‐
       shot/bash-master.tar.gz.

       Once you have determined that a bug
       actually exists,	 use  the  bashbug
       command to submit a bug report.	If
       you  have a fix, you are encouraged
       to mail that as well!   Suggestions
       and `philosophical' bug reports may
       be  mailed  to  bug-bash@gnu.org or
       posted  to  the	Usenet	 newsgroup
       gnu.bash.bug.

       ALL bug reports should include:

       The version number of bash
       The hardware and operating system
       The compiler used to compile
       A description of the bug behaviour
       A short script or `recipe' which
       exercises the bug

       bashbug	inserts	 the  first  three
       items automatically into	 the  tem‐
       plate  it provides for filing a bug
       report.

       Comments and bug reports concerning
       this manual page should be directed
       to chet.ramey@case.edu.

BUGS
       It's too big and too slow.

       There are some  subtle  differences
       between	bash  and traditional ver‐
       sions of sh, mostly because of  the
       POSIX specification.

       Aliases are confusing in some uses.

       Shell  builtin  commands	 and func‐
       tions	  are	   not	     stop‐
       pable/restartable.

       Compound	 commands  and command se‐
       quences of the form `a ; b ; c' are
       not handled gracefully when process
       suspension is  attempted.   When	 a
       process is stopped, the shell imme‐
       diately	executes  the next command
       in the sequence.	  It  suffices	to
       place  the sequence of commands be‐
       tween parentheses to force it  into
       a subshell, which may be stopped as
       a unit.

       Array  variables	 may  not (yet) be
       exported.

       There may be only  one  active  co‐
       process at a time.

GNU Bash 5.2 2022 September 19	   BASH(1)
```
