
(function ($) {
	$.helpContent = {
	"DU": {
		"CONTENT": [
			{
				"content": "On this page, you can install the applications.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Enter an URL that links to the application.",
					"Enter the container’s UUID (Universally Unique Identifier).",
					"If the URL requires a username and password to download applications, you need to enter them. If the URL doesn’t require a username or password, leave them blank.",
					"Click OK to save."
				],
				"title": "To install an application:",
				"type": "step"
			}
		],
		"TITLE": "Deployment Unit"
	},
	"EU": {
		"CONTENT": [
			{
				"content": "This page allows you to start or stop the applications.",
				"type": "paragraph"
			}
		],
		"TITLE": "Execution Unit"
	},
	"PINManagement": {
		"CONTENT": [
			{
				"content": "You can configure your PIN code on this page.",
				"type": "paragraph"
			},
			{
				"content": "Shows the status of your SIM card.",
				"title": "SIM Card Status",
				"type": "name"
			},
			{
				"content": "You can select whether to enable this function or not. Once the PIN Lock function is enabled, every time you start the device with this SIM card inserted, you need to enter the PIN code. But you can go to enable the Auto-unlock PIN function, which could save you this trouble.",
				"title": "PIN Lock",
				"type": "name"
			},
			{
				"content": "When the PIN code is required upon device restarting, it will be validated automatically once. If validation failed, you need to enter the PIN code on the PIN Management page.",
				"title": "Auto-unlock PIN",
				"type": "name"
			},
			{
				"content": "Personal Identification Number of the SIM card. It consists of 4-8 digits.",
				"title": "PIN",
				"type": "name"
			},
			{
				"content": "PIN Unlocked Key. It consists of 8 digits.",
				"title": "PUK",
				"type": "name"
			},
			{
				"content": "Shows how many attempts are left for you to try entering the PIN or PUK code. You have 3 attempts at most for entering the PIN code and 10 attempts at most for entering the PUK code.",
				"title": "Remaining Attempts",
				"type": "name"
			}
		],
		"TITLE": "PIN Management"
	},
	"accessControl": {
		"CONTENT": [
			{
				"content": "Access Control is used to allow or block specific client devices from accessing the network. When a device is blocked, it is unable to communicate with other devices or connect to the Internet.",
				"section": "s_access_control",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On to enable Access Control.",
					{
						"children": [
							{
								"content": "A. If you want to block access from the devices in the list below, select Deny List.",
								"section": "s_access_control",
								"type": "paragraph"
							},
							{
								"content": "B. If you want to allow access only from the devices in the list below, select Allow List.",
								"section": "s_access_control",
								"type": "paragraph"
							}
						],
						"content": "Select an access mode according to the needs and click Save.",
						"section": "s_access_control",
						"type": "paragraph"
					},
					"In Devices in Deny List/Allow List section, click Add. Enter the Device Name and MAC Address of the device. Click Save."
				],
				"section": "s_access_control",
				"title": "To control access",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"section": "s_access_control",
				"type": "paragraph"
			},
			{
				"content": "Online Devices",
				"section": "s_online_device",
				"type": "title"
			},
			{
				"content": "This table displays the information of all connected devices.",
				"section": "s_online_device",
				"type": "paragraph"
			}
		],
		"TITLE": "Access Control"
	},
	"advanceLte": {
		"CONTENT": [
			{
				"content": "It is enabled by default. You can disable it to prohibit Internet access.",
				"title": "Mobile Data",
				"type": "name"
			},
			{
				"content": "It is disabled by default. If disabled, data service is not allowed when roaming. If enabled, data service is allowed when roaming, but may incur significant roaming charges.",
				"title": "Data Roaming",
				"type": "name"
			},
			{
				"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
				"title": "NAT",
				"type": "name"
			},
			{
				"content": "The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.",
				"title": "Network Mode",
				"type": "name"
			},
			{
				"content": "The name of the profile you've selected.",
				"title": "Profile Name",
				"type": "name"
			},
			{
				"content": "Select the type of your PDP (Packet Data Protocol).",
				"title": "PDP Type",
				"type": "name"
			},
			{
				"content": "Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.",
				"title": "APN",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "No any authentication is needed.",
						"title": "NONE",
						"type": "name"
					},
					{
						"content": "Password Authentication Protocol. This protocol allows the device to establish authentication with the peer using two handshakes. Select this option if the ISP requires this authentication type.",
						"title": "PAP",
						"type": "name"
					},
					{
						"content": "Challenge Handshake Authentication Protocol. This protocol allows the device to establish authentication with the peer using three handshakes and checking the peer identity periodically. Select this option if the ISP requires this authentication type.",
						"title": "CHAP",
						"type": "name"
					}
				],
				"content": "Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Create a new dial-up profile. Up to 8 profiles can be added.",
				"title": "Create Profile",
				"type": "name"
			},
			{
				"content": "External antenna is off by default. After enabling, the external antenna will replace the built-in antenna. Please confirm that you have installed two external antennas, otherwise the mobile network of the device will not work normally. And please disable this function when the external antenna is not installed.",
				"display": "INCLUDE_LTE_ANTENNA_TYPE == 1",
				"title": "External Antennas",
				"type": "name"
			}
		],
		"TITLE": "Mobile WAN"
	},
	"alg": {
		"CONTENT": [
			{
				"content": "ALG (Application Layer Gateway) allows customized NAT (Network Address Translation) traversal filters to be plugged into the gateway to support address and port translation for certain application layer \"control/data\" protocols FTP, TFTP, H323 etc. Enabling ALG is recommended.",
				"type": "paragraph"
			},
			{
				"content": "If enabled, it allows Point-to-Point sessions to be tunneled through an IP network and passed through the router.",
				"title": "PPTP Pass-through",
				"type": "name"
			},
			{
				"content": "If enabled, it allows Layer 2 Point-to-Point sessions to be tunneled through an IP network and passed through the router.",
				"title": "L2TP Pass-through",
				"type": "name"
			},
			{
				"content": "If enabled, it allows IPSec (Internet Protocol Security) to be tunneled through an IP network and passed through the router. IPSec uses cryptographic security services to ensure private and secure communications over IP networks.",
				"title": "IPSec Pass-through",
				"type": "name"
			},
			{
				"content": "If enabled, it allows FTP (File Transfer Protocol) clients and servers to transfer data via NAT.",
				"title": "FTP ALG",
				"type": "name"
			},
			{
				"content": "If enabled, it allows TFTP (Trivial File Transfer Protocol) clients and servers to transfer data via NAT.",
				"title": "TFTP ALG",
				"type": "name"
			},
			{
				"content": "If enabled, it allows Microsoft NetMeeting clients to communicate via NAT.",
				"title": "H323 ALG",
				"type": "name"
			},
			{
				"content": "If enabled, it allows media player clients to communicate with streaming media servers via NAT.",
				"title": "RTSP ALG",
				"type": "name"
			},
			{
				"content": "If enabled, it allows clients communicate with SIP (Session Initiation Protocol) servers via NAT.",
				"title": "SIP ALG",
				"type": "name"
			}
		],
		"TITLE": "ALG"
	},
	"applicationList": {
		"CONTENT": [
			{
				"content": "On this page, you can view the Application List. The Application List shows information about PID, Command, State, CPU Time, Priority, and Memory. You can filter the applications by their state. When the application state is Running, the state value is in green. When the application state is Dead or Zombie, the state value is in red.",
				"type": "paragraph"
			}
		],
		"TITLE": "Application List"
	},
	"arpBind": {
		"CONTENT": [
			{
				"content": "IP & MAC Binding (also known as ARP Binding) is useful for controlling access of a specific device in the LAN by binding the IP address and the MAC address of the device together. IP & MAC binding also prevents other devices from using a specific IP address.",
				"section": "s_ip_mac_binding",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Enter the MAC Address of the device.",
					"Enter an IP Address that you want to bind to the above MAC address.",
					"Select Enable This Entry.",
					"Click Save."
				],
				"section": "s_ip_mac_binding",
				"title": "To set up a device with IP & MAC Binding",
				"type": "step"
			},
			{
				"content": "Note<br>1. You cannot bind the same IP address to more than one MAC address.<br>2. If you want to disable this entry, click the Bulb icon.",
				"section": "s_ip_mac_binding",
				"type": "paragraph"
			},
			{
				"content": "ARP List",
				"section": "s_arp_list",
				"type": "title"
			},
			{
				"content": "This table displays the MAC address and IP address of the currently connected device(s).",
				"section": "s_arp_list",
				"type": "paragraph"
			}
		],
		"TITLE": "IP & MAC Binding"
	},
	"authThirdParty": {
		"CONTENT": [
			{
				"content": "Once enabled, we will share your clients' information with third-party services to identify your clients better. We won't save your private information.",
				"type": "paragraph"
			}
		],
		"TITLE": "Authorize Third-Party Services"
	},
	"backNRestore": {
		"CONTENT": [
			{
				"content": "The Backup & Restore feature allows you to back up the router's current configuration for recovery, or simply restore the router to default settings.",
				"type": "paragraph"
			},
			{
				"content": "<strong>Note</strong><br>Please do NOT power off the router during the backup or restore process.",
				"type": "paragraph"
			},
			{
				"content": "Backup",
				"section": "s_backup",
				"type": "title"
			},
			{
				"content": "It's highly recommended to back up the current configuration, in case a recovery is needed to restore the router to its previous state.",
				"section": "s_backup",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Backup.",
					"Wait for the router to back up the current configuration."
				],
				"section": "s_backup",
				"title": "To backup current configuration",
				"type": "step"
			},
			{
				"content": "Restore",
				"section": "s_restore",
				"type": "title"
			},
			{
				"content": "You can restore the router to a previous status from a backup file.",
				"section": "s_restore",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Browse.",
					"Locate and select the backup file.",
					"Click Restore."
				],
				"section": "s_restore",
				"title": "To restore from a backup",
				"type": "step"
			},
			{
				"content": "Factory Default Restore",
				"section": "s_factory_default_restore",
				"type": "title"
			},
			{
				"content": "Factory Default Restore will erase the router’s settings.",
				"section": "s_factory_default_restore",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Restore</b>. Then confirm the action when prompted.",
					"Wait until the router is reset and reboots, then use your current login or cloud account to log in"
				],
				"section": "s_factory_default_restore",
				"title": "<b>To restore settings to their default values (except login and cloud account information)</b>",
				"type": "step"
			},
			{
				"content": [
					"Click <b>Factory Restore</b>. Then confirm the action when prompted.",
					"Wait until the router is reset and reboots, then create a password to log in."
				],
				"section": "s_factory_default_restore",
				"title": "<b>To restore all settings to their factory default values</b>",
				"type": "step"
			}
		],
		"TITLE": "Backup & Restore"
	},
	"basic3g": {
		"CONTENT": [
			{
				"content": "Select the checkbox to enable 3G/4G as a backup solution for Internet access.",
				"title": "" + (window['INCLUDE_WISP_DE']?'Enable the Wireless USB-Dongle as a backup solution for Internet access':'Enable 3G/4G as a backup solution for Internet access') + "",
				"type": "name"
			},
			{
				"content": "Displays whether or not a USB 3G/4G modem is plugged into the router.",
				"title": "" + (window['INCLUDE_WISP_DE']?'Wireless USB-Dongle Status':'USB 3G/4G Modem') + "",
				"type": "name"
			},
			{
				"content": "Displays the PIN status of the SIM card, including Failed to Connect Script, Ready, PIN Locked, PUK Locked, or Unknown Error.",
				"title": "" + (window['INCLUDE_WISP_DE']?'SIM PIN Status':'PIN Status') + "",
				"type": "name"
			},
			{
				"content": "Displays the ISP (Internet Service Provider) of the 3G or 4G network. You can select your mobile ISP after you enable 3G/4G as a backup solution for Internet access.",
				"title": "Mobile ISP",
				"type": "name"
			},
			{
				"content": "Displays whether or not the router is connected to the 3G or 4G network.",
				"title": "Connection Status",
				"type": "name"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'Mobile USB-Dongle Settings':'3G/4G Settings') + ""
	},
	"cloudBasic": {
		"CONTENT": [
			{
				"content": "" + ($.getBrandConfig('name')) + " Cloud service lets you remotely monitor your network in real-time,access and manage your " + ($.getBrandConfig('name')) + " devices from the Internet at anytime and anywhere.",
				"type": "paragraph"
			},
			{
				"content": "Account Information",
				"display": "$.helpControl.cloudLogin",
				"type": "title"
			},
			{
				"content": "Displays your " + ($.getBrandConfig('name')) + " Cloud account information. You can edit the account information by clicking the Edit icon.",
				"display": "$.helpControl.cloudLogin",
				"type": "paragraph"
			},
			{
				"content": "Device Information",
				"display": "$.helpControl.cloudLogin",
				"type": "title"
			},
			{
				"content": "Displays your device information, including the cloud account that is managing the device.",
				"display": "$.helpControl.cloudLogin",
				"type": "paragraph"
			},
			{
				"content": "Bound Accounts",
				"display": "$.helpControl.cloudLogin&&$.helpControl.cloudRole==0",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'You can bind more than one ' + ($.getBrandConfig('name')) + ' account with this router to let more family members to manage your home network. This table displays all the cloud accounts that are currently bound to it.':'This table displays all the cloud accounts that are currently bound to the device.') + "",
				"display": "$.helpControl.cloudLogin&&$.helpControl.cloudRole==0",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Bind.",
					"Enter the registered email that you want to bind.",
					"Click Save."
				],
				"display": "$.helpControl.cloudLogin&&$.helpControl.cloudRole==0",
				"title": "" + (window['INCLUDE_WISP_DE']?'To bind a new user account with this router':'To bind a user account') + "",
				"type": "step"
			}
		],
		"TITLE": "" + ($.getBrandConfig('name')) + " Cloud"
	},
	"cwmp": {
		"CONTENT": [
			{
				"content": "CWMP (CPE WAN Management Protocol, also called TR-069) allows Auto-Configuration Server (ACS) to perform auto-configuration, provision, connection, and diagnostics to this device. You may configure this function under your ISP's instructions.",
				"type": "paragraph"
			},
			{
				"content": "Toggle On to enable the CWMP (CPE WAN Management Protocol) feature.",
				"title": "CWMP",
				"type": "name"
			},
			{
				"content": "Enable this feature to send an Inform message to the ACS (Auto Configuration Server) periodically.",
				"title": "Inform",
				"type": "name"
			},
			{
				"content": "Enter the time in seconds when the Inform message will be sent to the ACS.",
				"title": "Inform Interval",
				"type": "name"
			},
			{
				"content": "Enter the web address of the ACS which is provided by your ISP.",
				"title": "ACS URL",
				"type": "name"
			},
			{
				"content": "Enter the username and password to log in to the ACS server.",
				"title": "ACS Username/Password",
				"type": "name"
			},
			{
				"content": "Select which interface to be used by the TR-069 client.",
				"title": "Interface used by TR-069 client",
				"type": "name"
			},
			{
				"content": "Toggle to enable or disable this feature.",
				"title": "Display SOAP messages on serial console",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the username and password for the ACS server to log in the router.",
						"title": "Username/Password",
						"type": "name"
					},
					{
						"content": "Click Manual and enter a path, or click Random to generate a random path.",
						"title": "Path",
						"type": "name"
					},
					{
						"content": "Enter the port and URL that connects to the ACS server.",
						"title": "Port/URL",
						"type": "name"
					}
				],
				"content": "Select this checkbox to enable authentication for the connection request.",
				"title": "Connection Request Authentication",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the maximum keep alive time period.",
						"title": "STUN Maximum Keep Alive Period",
						"type": "name"
					},
					{
						"content": "Enter the minimum keep alive time period.",
						"title": "STUN Minimum Keep Alive Period",
						"type": "name"
					},
					{
						"content": "Enter the STUN server address.",
						"title": "STUN Server Address",
						"type": "name"
					},
					{
						"content": "Enter the STUN server port.",
						"title": "STUN Server Port",
						"type": "name"
					},
					{
						"content": "Enter the STUN server username.",
						"title": "STUN Server Username",
						"type": "name"
					},
					{
						"content": "Enter the STUN server password.",
						"title": "STUN Server Password",
						"type": "name"
					}
				],
				"content": "Select this checkbox to enable STUN for the connection request.",
				"title": "Simple Traversal of UDP over NATs",
				"type": "name"
			},
			{
				"content": "Click to get the methods to support CWMP.",
				"display": "0",
				"title": "Get RPC methods",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Allow every IP address or a specific IP address from Remote ACS (from WAN interface) to connect CPE.",
						"display": "INCLUDE_CWMP_CONNECTION_ACL",
						"title": "Remote",
						"type": "name"
					},
					{
						"content": "Allow any Local ACS (from LAN interface) to connect CPE.",
						"display": "INCLUDE_CWMP_CONNECTION_ACL",
						"title": "Local",
						"type": "name"
					}
				],
				"content": "Configure CWMP ACL (Access Control List).",
				"display": "INCLUDE_CWMP_CONNECTION_ACL",
				"title": "CWMP ACL",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Toggle On to enable the server verification of CA certificate.",
						"display": "INCLUDE_CWMP_SSL_VERIFY_PEER",
						"title": "CA certificate",
						"type": "name"
					},
					{
						"content": "Toggle On to enable the server verification with a custom CA certificate.",
						"display": "INCLUDE_CWMP_SSL_CERT_SETTING",
						"title": "Custom Certificate",
						"type": "name"
					},
					{
						"content": "Upload a custom CA cerfificate File.",
						"display": "INCLUDE_CWMP_SSL_CERT_SETTING",
						"title": "Upload CA cerfificate",
						"type": "name"
					}
				],
				"content": "Configure CWMP CA Certificate.",
				"display": "INCLUDE_CWMP_SSL_VERIFY_PEER",
				"title": "Certificate",
				"type": "name"
			}
		],
		"TITLE": "CWMP Settings"
	},
	"dataSettings": {
		"CONTENT": [
			{
				"content": "On this page you can view the data statistics and set a data limit to better control your data usage so that you will not exceed the data package provided by your carrier.",
				"type": "paragraph"
			},
			{
				"content": "You can view the total data used. If you want to view the monthly data used, you can toggle on <b>Monthly Data Statistics</b>.  Note that you'd better send messages to your carrier for the most accurate data usage statistics.",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle on <b>Data Limit</b>.",
					"Enter the total allowance provided by your carrier. When your data usage reaches the allowance, the device will automatically disconnect from the internet.",
					"Enter the usage alert percentage. When your data usage reaches this proportion of the total allowance, you will receive a message.",
					"Enter the phone number via which you will receive the alert message. You will also receive a message if the device automatically disconnects from the internet when your data usage reaches the allowance.",
					"Toggle on <b>Monthly Data Statistics</b> and enter the start date if you want to view the monthly data used and set a monthly data limit.",
					"Click <b>Save</b>."
				],
				"title": "To set a data limit",
				"type": "step"
			}
		],
		"TITLE": "Data Settings"
	},
	"ddns": {
		"CONTENT": [
			{
				"content": "DDNS (Dynamic Domain Name System) allows you to assign a fixed host and domain name to a dynamic Internet IP address. It is useful when you are hosting your own website, FTP server, or another server behind the router. To begin, you need to sign up with a Dynamic DNS service provider such as <a href='http//www.dyndns.com'>www.dyndns.com</a>.",
				"type": "paragraph"
			},
			{
				"content": [
					"Select a Dynamic DNS service provider: " + ($.getBrandConfig('name')) + ",Dyndns,or NO-IP. It is recommended that you select " + ($.getBrandConfig('name')) + " so you can enjoy " + ($.getBrandConfig('name')) + "’s superior DDNS service.",
					"If you select " + ($.getBrandConfig('name')) + " DDNS,click <b>Log in</b> and log in with your " + ($.getBrandConfig('name')) + " ID.If you select Dyndns or NO-IP,continue with the steps below:",
					"Enter the username and password of the Dynamic DNS account. If you don’t have a DDNS account, click <b>Go to Register</b> to register first.",
					"Enter the domain name you received from the Dynamic DNS service provider.",
					"Click Log in and click Save."
				],
				"display": "($.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1) && INCLUDE_DDNS_IPV6 === 0",
				"title": "To set up a Dynamic DNS",
				"type": "step"
			},
			{
				"content": [
					"Select a Dynamic DNS service provider: " + ($.getBrandConfig('name')) + ",Dyndns,or NO-IP. It is recommended that you select " + ($.getBrandConfig('name')) + " so you can enjoy " + ($.getBrandConfig('name')) + "’s superior DDNS service.",
					"If you select " + ($.getBrandConfig('name')) + " DDNS,click <b>Log in</b> and log in with your " + ($.getBrandConfig('name')) + " ID.If you select Dyndns or NO-IP,continue with the steps below:",
					"Enter the username and password of the Dynamic DNS account. If you don’t have a DDNS account, click <b>Go to Register</b> to register first.",
					"Enter the domain name you received from the Dynamic DNS service provider.",
					"If you need to update the ipv6 address of the domain name under dual-stack dial-up or dslite dial-up, please enable Via IPv6",
					"Click Log in and click Save."
				],
				"display": "($.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1) && INCLUDE_DDNS_IPV6 === 1",
				"title": "To set up a Dynamic DNS",
				"type": "step"
			},
			{
				"content": "If you want to use a new DDNS account, please log out first, and then log in with the new account.",
				"display": "$.helpControl.ddnsStep === undefined || $.helpControl.ddnsStep === 1",
				"title": "Note",
				"type": "paragraph"
			},
			{
				"content": "Domain Name List",
				"display": "$.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1",
				"type": "title"
			},
			{
				"content": "This table displays the Dynamic DNS domain names that are registered to your " + ($.getBrandConfig('name')) + " Cloud account.",
				"display": "$.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Register.",
					"Enter the domain name.",
					"Click Save."
				],
				"display": "$.helpControl.ddnsStep === 0 && $.helpControl.cloudLogin === 1",
				"title": "To register a new domain name",
				"type": "step"
			}
		],
		"TITLE": "Dynamic DNS Settings"
	},
	"ddos": {
		"CONTENT": [
			{
				"content": "SPI (Stateful Packet Inspection) Firewall prevents cyber attacks and validates the traffic that is passing through the router based on the protocol. By default, this feature is enabled.",
				"display": "INCLUDE_FIREWALL_LEVEL == 0 && INCLUDE_ADVANCED_FIREWALL == 0",
				"section": "s_spi_firewall",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "High-level firewall allows outgoing HTTP, HTTPS, SMTP, POP3, IMAP, and SSH service connections, and silently drops unknown incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0",
						"section": "s_firewall_level",
						"title": "High",
						"type": "name"
					},
					{
						"content": "Medium-level firewall allows all outgoing connections, and silently drops unknown incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0",
						"section": "s_firewall_level",
						"title": "Medium",
						"type": "name"
					},
					{
						"content": "Low-level firewall allows all outgoing connections and incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0",
						"section": "s_firewall_level",
						"title": "Low",
						"type": "name"
					}
				],
				"content": "",
				"display": "INCLUDE_FIREWALL_LEVEL == 1 && INCLUDE_ADVANCED_FIREWALL == 0",
				"section": "s_spi_firewall",
				"type": "paragraph"
			},
			{
				"content": "DoS Protection",
				"display": "INCLUDE_ADVANCED_FIREWALL == 0",
				"section": "s_dos_protection",
				"type": "title"
			},
			{
				"content": "DoS (Denial of Service) Protection protects the LAN against DoS attacks from flooding the network with server requests. You can filter the following three kinds of attacks according to the needs. There are four levels for each filtering",
				"section": "s_dos_protection",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "No protection.",
						"section": "s_dos_protection",
						"title": "Off",
						"type": "name"
					},
					{
						"content": "Low-level of protection and low impact on router performance.",
						"section": "s_dos_protection",
						"title": "Low",
						"type": "name"
					},
					{
						"content": "Moderate-level of protection and semi-noticeable impact on router performance.",
						"section": "s_dos_protection",
						"title": "Middle",
						"type": "name"
					},
					{
						"content": "High-level of protection but a noticeable impact on router performance.",
						"section": "s_dos_protection",
						"title": "High",
						"type": "name"
					}
				],
				"content": "",
				"section": "s_dos_protection",
				"type": "paragraph"
			},
			{
				"content": "Enable to prevent the ICMP (Internet Control Message Protocol) flood attack.",
				"section": "s_dos_protection",
				"title": "ICMP-Flood Attack Filtering",
				"type": "name"
			},
			{
				"content": "Enable to prevent the UDP (User Datagram Protocol) flood attack.",
				"section": "s_dos_protection",
				"title": "UDP-Flood Attack Filtering",
				"type": "name"
			},
			{
				"content": "Enable to prevent the TCP-SYN (Transmission Control Protocol-Synchronize) flood attack.",
				"section": "s_dos_protection",
				"title": "TCP-Flood Attack Filtering",
				"type": "name"
			},
			{
				"content": "Blocked DoS Host List",
				"section": "s_blocked_dos_host_list",
				"type": "title"
			},
			{
				"content": "This table displays the IP address and MAC address of the blocked DoS host(s).",
				"section": "s_blocked_dos_host_list",
				"type": "paragraph"
			},
			{
				"content": "DoS Protection Level Settings",
				"section": "s_dos_protection_level_settings",
				"type": "title"
			},
			{
				"content": "The DoS Protection protects the router from ICMP-Flood, UDP-Flood, and TCP-SYN-Flood attacks. Here you can specify the thresholds to trigger the corresponding protection.",
				"section": "s_dos_protection_level_settings",
				"type": "paragraph"
			},
			{
				"content": "Enter a value between 5 and 3600 to trigger the ICMP-Flood protection immediately when the number of ICMP packets exceeds the preset threshold value.",
				"section": "s_dos_protection_level_settings",
				"title": "ICMP-Flood Protection Level",
				"type": "name"
			},
			{
				"content": "Enter a value between 5 and 3600 to trigger the UDP-Flood protection immediately when the number of UDP packets exceeds the preset threshold value.",
				"section": "s_dos_protection_level_settings",
				"title": "UDP-Flood Protection Level",
				"type": "name"
			},
			{
				"content": "Enter a value between 5 and 3600 to trigger the TCP-SYN-Flood protection immediately when the number of TCP-SYN packets exceeds the preset threshold value.",
				"section": "s_dos_protection_level_settings",
				"title": "TCP-SYN-Flood Protection Level",
				"type": "name"
			}
		],
		"TITLE": "" + ((INCLUDE_ADVANCED_FIREWALL == 1) ? 'DoS Protection' : ((INCLUDE_FIREWALL_LEVEL == 1) ? 'Security Level' : 'Firewall') ) + ""
	},
	"deviceIsolation": {
		"CONTENT": [
			{
				"content": "While isolated, isolate devices (these devices) can still access the Internet and communicate with other isolated devices. However, isolated devices (these devices) cannot transfer data with devices on your home, including managing gateway devices accessing USB devices, etc.",
				"type": "paragraph"
			}
		],
		"TITLE": "Device Isolation"
	},
	"dhcp": {
		"CONTENT": [
			{
				"content": "The DHCP (Dynamic Host Configuration Protocol) server is enabled by default and dynamically assigns TCP/IP parameters to client devices from the IP Address Pool. DO NOT disable DHCP unless you have another DHCP server, or you want to manually assign the TCP/IP parameters to every client device on the network.",
				"section": "s_dhcp_server",
				"type": "paragraph"
			},
			{
				"content": "Select the IP version to modify the corresponding settings.",
				"section": "s_dhcp_server",
				"title": "IP Version",
				"type": "name"
			},
			{
				"content": "IPv4",
				"section": "s_dhcp_server",
				"type": "title2"
			},
			{
				"content": "The unique physical address assigned to the Ethernet (LAN) port of the router.",
				"section": "s_dhcp_server",
				"title": "MAC Address",
				"type": "name"
			},
			{
				"content": "Displays the router's default IP address which is used to log in to the router's web management page. You can change it to another one.",
				"section": "s_dhcp_server",
				"title": "IP Address",
				"type": "name"
			},
			{
				"content": "Select an assigned identifier used by the LAN port to route Internal and External traffic or enter a new subnet mask.",
				"section": "s_dhcp_server",
				"title": "Subnet Mask",
				"type": "name"
			},
			{
				"content": "If the new LAN IP address is not in the same subnet with the old one, the IP Address Pool in the DHCP server will be automatically configured; however, the Virtual Server and DMZ Host will not take effect until they are reconfigured.",
				"section": "s_dhcp_server",
				"title": "Note",
				"type": "paragraph"
			},
			{
				"content": "The IGMP (Internet Group Management Protocol) Snooping feature allows the router to only forward multicast traffic to ports that have requested them.",
				"section": "s_dhcp_server",
				"title": "IGMP Snooping",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable Second IP and enter the secondary IP address and subnet mask to be used to access the web-based management page .",
				"section": "s_dhcp_server",
				"title": "Second IP",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the range of IP addresses that can be leased to the clients.",
						"section": "s_dhcp_server",
						"title": "IP Address Pool",
						"type": "name"
					},
					{
						"content": "Enter the time duration (between 1 and 2880 minutes) in which an IP address is leased to a client. The default value is 120.",
						"section": "s_dhcp_server",
						"title": "Address Lease Time",
						"type": "name"
					},
					{
						"content": "Keep the default gateway address, or specify a default gateway if your network has multiple gateways. This field is optional.",
						"section": "s_dhcp_server",
						"title": "Default Gateway",
						"type": "name"
					},
					{
						"content": "Enter the DHCP domain name if your internet service provider has provided one. This field is optional.",
						"section": "s_dhcp_server",
						"title": "Default Domain",
						"type": "name"
					},
					{
						"content": "Keep the default primary DNS server address, or enter the one provided by your service provider. This field is optional.",
						"section": "s_dhcp_server",
						"title": "Primary DNS",
						"type": "name"
					},
					{
						"content": "Enter the secondary DNS address if your internet service provider has provided one. This field is optional.",
						"section": "s_dhcp_server",
						"title": "Secondary DNS",
						"type": "name"
					}
				],
				"content": "Select this option if you want the router to provide the TCP/IP configuration for all the PC(s) that are connected to it on the LAN.",
				"section": "s_dhcp_server",
				"title": "DHCP Server",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "The IP address of the remote DHCP server that runs on the WAN side.",
						"section": "s_dhcp_server",
						"title": "Remote Server Address",
						"type": "name"
					}
				],
				"content": "Select this option if you want this group to function as a DHCP relay agent that forwards the DHCP requests from local PCs to the remote DHCP server that runs on the WAN side.",
				"section": "s_dhcp_server",
				"title": "DHCP Relay",
				"type": "name"
			},
			{
				"content": "IPv6",
				"section": "s_dhcp_server",
				"type": "title2"
			},
			{
				"content": "Displays the group name of the current DHCP server.",
				"section": "s_dhcp_server",
				"title": "Group",
				"type": "name"
			},
			{
				"content": "Select a type to assign IPv6 addresses to the computers in your LAN.",
				"section": "s_dhcp_server",
				"title": "Address Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select the checkbox to enable the RDNSS feature.",
						"section": "s_dhcp_server",
						"title": "Enable RDNSS",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Enter the ULA Prefix.",
								"section": "s_dhcp_server",
								"title": "ULA Prefix",
								"type": "name"
							},
							{
								"content": "Enter the ULA Prefix Length. The default is 64.",
								"section": "s_dhcp_server",
								"title": "ULA Prefix Length",
								"type": "name"
							}
						],
						"content": "Select the checkbox to enable the ULA Prefix feature.",
						"section": "s_dhcp_server",
						"title": "Enable ULA Prefix",
						"type": "name"
					}
				],
				"content": "Select this option to assign IPv6 addresses to the computers in your LAN via RADVD.",
				"section": "s_dhcp_server",
				"title": "RADVD",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the starting/ending IPv6 address provided by the ISP.",
						"section": "s_dhcp_server",
						"title": "Starting/Ending IPv6 Address",
						"type": "name"
					},
					{
						"content": "Enter the time duration in which an IPv6 address is leased to a client. The default value is 7200.",
						"section": "s_dhcp_server",
						"title": "Address Lease Time",
						"type": "name"
					}
				],
				"content": "Select this option to assign IPv6 addresses to the computers in your LAN via DHCPv6 Server.",
				"section": "s_dhcp_server",
				"title": "DHCPv6 Server",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select a WAN connection from the drop-down list to delegate the prefix by the DHCPv6 server from the ISP.",
						"section": "s_dhcp_server",
						"title": "Delegated",
						"type": "name"
					},
					{
						"content": "Enter a static IPv6 prefix and IPv6 site prefix length. The default length is 64.",
						"section": "s_dhcp_server",
						"title": "Static",
						"type": "name"
					}
				],
				"content": "Select Delegated to get a prefix delegation from a WAN connection, or Static to designate an address prefix manually. Clients in LAN will generate an IPv6 address with this prefix.",
				"section": "s_dhcp_server",
				"title": "Site Prefix Type",
				"type": "name"
			},
			{
				"content": "Client List",
				"section": "s_client_list",
				"type": "title"
			},
			{
				"content": "Displays the information of currently connected devices.",
				"section": "s_client_list",
				"type": "paragraph"
			},
			{
				"content": "Address Reservation",
				"section": "s_address_reservation",
				"type": "title"
			},
			{
				"content": "Displays the corresponding parameters of IP-reserved devices.",
				"section": "s_address_reservation",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Click <b>Scan</b> to choose a currently connected device from the DHCP Client List; or enter the MAC address of your desired client in the MAC Address field and the IP address that you want to reserve for the client in the IP Address field.",
					"Select the group that the client belongs to.",
					"Select <b>Enable This Entry</b>.",
					"Click <b>Save</b>."
				],
				"section": "s_address_reservation",
				"title": "To reserve an IP address for an DHCP client",
				"type": "step"
			},
			{
				"content": "If you want to disable this entry, click the Bulb icon.",
				"section": "s_address_reservation",
				"type": "paragraph"
			},
			{
				"content": "Condition Pool",
				"section": "s_condition_pool",
				"type": "title"
			},
			{
				"content": "Condition Pool is used to configure IP address pools for certain devices or is used under the guidance of your device provider. The table displays the corresponding parameters of all the condition pools.",
				"section": "s_condition_pool",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Give a description to the condition pool in the Device Name field.",
					"Enter a value to identify the vendor and functionality of the DHCP client.",
					"Enter the starting/ending IP address to decide the IP address range the DHCP server can assign to clients.",
					"Enter the default gateway of the DHCP server.",
					"Select a device type from the drop-down list to decide which kind of device will obtain IP address from this pool.",
					"Select an option from the drop-down list and enter the option value.",
					"The Option is mainly used to verify whether the IP originates from a legitimate DHCP server. This is determined by checking whether the DHCP message contains the configured option value and whether it is correct, thereby deciding whether to use the IP assigned by that DHCP message.",
					"Select a group from the drop-down list.",
					"Select <b>Enable This Entry</b>.",
					"Click <b>Save</b>."
				],
				"section": "s_condition_pool",
				"title": "To add a condition pool",
				"type": "step"
			},
			{
				"content": "If you want to disable this entry, click the Bulb icon.",
				"section": "s_condition_pool",
				"type": "paragraph"
			},
			{
				"content": "Flow Control",
				"display": "INCLUDE_FLOW_CONTROL",
				"type": "title"
			},
			{
				"content": "With this option enabled, when a device gets overloaded it will send a PAUSE frame to notify the peer device to stop sending data for a specified period of time, thus avoiding the packet loss caused by congestion.",
				"display": "INCLUDE_FLOW_CONTROL",
				"type": "paragraph"
			}
		],
		"TITLE": "DHCP Server"
	},
	"dhcpAP": {
		"CONTENT": [
			{
				"content": "DHCP (Dynamic Host Configuration Protocol) server dynamically assigns TCP/IP configuration to the client devices from an IP address pool. DO NOT disable the default DHCP server unless you have another DHCP server or you wish to manually assign the TCP/IP configuration to individual clients on your network.",
				"type": "paragraph"
			},
			{
				"content": "Enter the range of IP addresses that can be leased to the clients.",
				"title": "IP Address Pool",
				"type": "name"
			},
			{
				"content": "Enter the time duration that an IP address is leased to the client between 1 and 2880 minutes.",
				"title": "Address Lease Time",
				"type": "name"
			},
			{
				"content": "Enter the LAN IP address. (Optional)",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "Enter the DNS server addresses as provided by your ISP. (Optional)",
				"title": "DNS Server/Secondary DNS Server",
				"type": "name"
			},
			{
				"content": "Client List",
				"section": "s_client_list",
				"type": "title"
			},
			{
				"content": "Displays the total number of the associated DHCP clients.",
				"section": "s_client_list",
				"title": "Total Clients",
				"type": "name"
			},
			{
				"content": "Displays the name of the DHCP client.",
				"section": "s_client_list",
				"title": "Client Name",
				"type": "name"
			},
			{
				"content": "Displays the MAC address.",
				"section": "s_client_list",
				"title": "MAC Address",
				"type": "name"
			},
			{
				"content": "Displays the allocated IP address to the client by the DHCP server.",
				"section": "s_client_list",
				"title": "Assigned IP Address",
				"type": "name"
			},
			{
				"content": "Displays the time duration of the IP address that has been leased to the client.",
				"section": "s_client_list",
				"title": "Leased Time",
				"type": "name"
			},
			{
				"content": "Click to update the DHCP Client List.",
				"section": "s_client_list",
				"title": "Refresh",
				"type": "name"
			}
		],
		"TITLE": "DHCP Server"
	},
	"dhcpBasic": {
		"CONTENT": [
			{
				"content": "The DHCP (Dynamic Host Configuration Protocol) server is enabled by default and dynamically assigns TCP/IP parameters to client devices from the IP Address Pool. DO NOT disable DHCP unless you have another DHCP server, or you want to manually assign the TCP/IP parameters to every client device on the network.",
				"section": "s_dhcp_server",
				"type": "paragraph"
			},
			{
				"content": "Select the IP version to modify the corresponding settings.",
				"section": "s_dhcp_server",
				"title": "IP Version",
				"type": "name"
			},
			{
				"content": "IPv4",
				"section": "s_dhcp_server",
				"type": "title2"
			},
			{
				"content": "The unique physical address assigned to the Ethernet (LAN) port of the router.",
				"section": "s_dhcp_server",
				"title": "MAC Address",
				"type": "name"
			},
			{
				"content": "Displays the router's default IP address which is used to log in to the router's web management page. You can change it to another one.",
				"section": "s_dhcp_server",
				"title": "IP Address",
				"type": "name"
			},
			{
				"content": "Select an assigned identifier used by the LAN port to route Internal and External traffic or enter a new subnet mask.",
				"section": "s_dhcp_server",
				"title": "Subnet Mask",
				"type": "name"
			},
			{
				"content": "If the new LAN IP address is not in the same subnet with the old one, the IP Address Pool in the DHCP server will be automatically configured; however, the Virtual Server and DMZ Host will not take effect until they are reconfigured.",
				"section": "s_dhcp_server",
				"title": "Note",
				"type": "paragraph"
			},
			{
				"content": "Enter the range of IP addresses that can be leased to the clients.",
				"section": "s_dhcp_server",
				"title": "IP Address Pool",
				"type": "name"
			},
			{
				"content": "IPv6",
				"section": "s_dhcp_server",
				"type": "title2"
			},
			{
				"content": "Displays the group name of the current DHCP server.",
				"section": "s_dhcp_server",
				"title": "Group",
				"type": "name"
			},
			{
				"content": "Select a type to assign IPv6 addresses to the computers in your LAN.",
				"section": "s_dhcp_server",
				"title": "Address Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select the checkbox to enable the RDNSS feature.",
						"section": "s_dhcp_server",
						"title": "Enable RDNSS",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Enter the ULA Prefix.",
								"section": "s_dhcp_server",
								"title": "ULA Prefix",
								"type": "name"
							},
							{
								"content": "Enter the ULA Prefix Length. The default is 64.",
								"section": "s_dhcp_server",
								"title": "ULA Prefix Length",
								"type": "name"
							}
						],
						"content": "Select the checkbox to enable the ULA Prefix feature.",
						"section": "s_dhcp_server",
						"title": "Enable ULA Prefix",
						"type": "name"
					}
				],
				"content": "Select this option to assign IPv6 addresses to the computers in your LAN via RADVD.",
				"section": "s_dhcp_server",
				"title": "RADVD",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the starting/ending IPv6 address provided by the ISP.",
						"section": "s_dhcp_server",
						"title": "Starting/Ending IPv6 Address",
						"type": "name"
					},
					{
						"content": "Enter the time duration in which an IPv6 address is leased to a client. The default value is 7200.",
						"section": "s_dhcp_server",
						"title": "Address Lease Time",
						"type": "name"
					}
				],
				"content": "Select this option to assign IPv6 addresses to the computers in your LAN via DHCPv6 Server.",
				"section": "s_dhcp_server",
				"title": "DHCPv6 Server",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select a WAN connection from the drop-down list to delegate the prefix by the DHCPv6 server from the ISP.",
						"section": "s_dhcp_server",
						"title": "Delegated",
						"type": "name"
					},
					{
						"content": "Enter a static IPv6 prefix and IPv6 site prefix length. The default length is 64.",
						"section": "s_dhcp_server",
						"title": "Static",
						"type": "name"
					}
				],
				"content": "Select Delegated to get a prefix delegation from a WAN connection, or Static to designate an address prefix manually. Clients in LAN will generate an IPv6 address with this prefix.",
				"section": "s_dhcp_server",
				"title": "Site Prefix Type",
				"type": "name"
			},
			{
				"content": "Client List",
				"section": "s_client_list",
				"type": "title"
			},
			{
				"content": "Displays the information of currently connected devices.",
				"section": "s_client_list",
				"type": "paragraph"
			}
		],
		"TITLE": "LAN IP"
	},
	"diagnostic": {
		"CONTENT": [
			{
				"content": "The Diagnostics feature helps you run diagnostic test and troubleshoot your network connectivity problems.",
				"section": "s_diagnostic_tools",
				"type": "paragraph"
			},
			{
				"content": "Click to run the diagnostication.",
				"section": "s_diagnostic_tools",
				"title": "Start",
				"type": "name"
			},
			{
				"content": "Ping & Traceroute & Nslookup",
				"section": "s_diagnostic",
				"type": "title"
			},
			{
				"content": "This feature helps you run tests to diagnose network connectivity problems.",
				"section": "s_diagnostic",
				"type": "paragraph"
			},
			{
				"content": [
					{
						"children": [
							{
								"content": "Tests the connectivity between the router and a tested host and measures the round-trip time.",
								"section": "s_diagnostic",
								"title": "Ping",
								"type": "name"
							},
							{
								"content": "Displays the route (path) that the router passes to reach a tested host and measures transit delays of packets across an Internet Protocol network.",
								"section": "s_diagnostic",
								"title": "Traceroute",
								"type": "name"
							},
							{
								"content": "Queries the Domain Name System (DNS) to obtain the mapping between a domain name and IP address, or other DNS records.",
								"section": "s_diagnostic",
								"title": "Nslookup",
								"type": "name"
							}
						],
						"content": "Choose a test operation",
						"section": "s_diagnostic",
						"type": "paragraph"
					},
					"Enter the IP address or domain name of a tested host.",
					{
						"children": [
							{
								"content": "Specifies the number of ping requests. It’s recommended to keep the default value.",
								"section": "s_diagnostic",
								"title": "Ping Count",
								"type": "name"
							},
							{
								"content": "Specifies the size of ping packets. It’s recommended to keep the default value.",
								"section": "s_diagnostic",
								"title": "Ping Packet Size",
								"type": "name"
							},
							{
								"content": "If you chose <b>Traceroute</b>, you can click <b>Advanced</b> to modify the settings below",
								"section": "s_diagnostic",
								"type": "paragraph"
							},
							{
								"content": "Specifies the maximum number of test packet hops toward a destination. It’s recommended to keep the default value.",
								"section": "s_diagnostic",
								"title": "Traceroute Max TTL",
								"type": "name"
							}
						],
						"content": "(Optional) If you chose <b>Ping</b>, you can click <b>Advanced</b> to modify the settings below",
						"section": "s_diagnostic",
						"type": "paragraph"
					},
					"Click <b>Start</b> to run the test."
				],
				"section": "s_diagnostic",
				"title": "To run a test",
				"type": "step"
			},
			{
				"content": "Packet Capture",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_settings",
				"type": "title"
			},
			{
				"content": "This feature can capture the packets of the WAN interface and save the captured packets on the device or upload to the remote server.",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_settings",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Packet Capture Since some data packets may contain personal information (such as MAC, IP, etc., but will not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can later close it here, and the permission will be revoked).",
					"Set password of your root account.If you're using default login password, please change it.",
					"Set a Timeout duration after which Packet Capture will disable automatically.",
					"Set the maximum file size of captured packets according to Maximum memory usage.",
					"Select a WAN port to capture network packets.",
					"Set the direction of network packets.",
					"Set the filename of the capture file.",
					"Select the storage path of the capture file.",
					"Start capture."
				],
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_settings",
				"title": "To use Packet Capture",
				"type": "step"
			},
			{
				"content": "Packet Capture History",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_history",
				"type": "title"
			},
			{
				"content": "This table displays the history of capture and you can delete/upload/download the capture file.",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_history",
				"type": "paragraph"
			},
			{
				"content": "Remote File Server",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_upload",
				"type": "title"
			},
			{
				"content": "Settings of remote server, if you need to upload the capture file, please set your remote server URL,transaction protocol,username and password.",
				"display": "window['INCLUDE_PACKET_CAPTURE'] && $.userType == 'Admin'",
				"section": "s_packet_capture_upload",
				"type": "paragraph"
			}
		],
		"TITLE": "Diagnostic"
	},
	"diskSettings": {
		"CONTENT": [
			{
				"content": "This page displays details of all connected and mounted USB storage device.",
				"type": "paragraph"
			},
			{
				"content": "The Device Settings section displays the basic information of the USB storage device connected via the USB port. A USB flash disk usually has only one volume.",
				"type": "paragraph"
			},
			{
				"content": "The Modem Router will automatically active the first two connected USB storage devices or up to eight volumes in total.",
				"type": "paragraph"
			},
			{
				"content": "<strong>Supported USB Mass Storage:</strong> hard disk, flash disk or memory card reader.",
				"type": "paragraph"
			},
			{
				"content": "<strong>Supported File System Type:</strong> FAT32 and NTFS.",
				"type": "paragraph"
			},
			{
				"content": "<strong>Supported Volumes:</strong> Only two USB storage devices with up to eight volumes can be activated simultaneously. Up to four USB storage devices with eight volumes will be recognized.",
				"type": "paragraph"
			},
			{
				"content": "Usually, the router automatically detects any newly attached device. If not, click this button to scan and refresh the screen with the updated information.",
				"title": "Scan",
				"type": "name"
			},
			{
				"content": "Note A gray area represents a volume that is disabled. You can click the area to share the specific volume.",
				"title": "Active",
				"type": "name"
			},
			{
				"content": "Click this button to safely unmount the USB storage device before physically unplugging it from the USB port.<br><br>Note The Remove button only appears when the USB storage device is connected to the router. When the current volume is busy, you cannot remove the USB storage device.",
				"title": "Remove",
				"type": "name"
			}
		],
		"TITLE": "USB Storage Device"
	},
	"dmz": {
		"CONTENT": [
			{
				"content": "The DMZ (Demilitarized Zone) host feature allows a local host to be exposed to the Internet for a special-purpose service, such as Internet gaming or video conferencing. Basically, the DMZ allows a single computer on your LAN to open all its ports. This computer needs to be configured with a static IP address and have its DHCP client feature disabled. When DMZ is enabled, the DMZ host is totally exposed to the Internet, which may bring some potential safety hazard to the computer. If DMZ is not in use, please disable it in time.",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Enable DMZ.",
					"In the DMZ Host IP Address field, enter the IP Address of a local computer to set up as the DMZ host.",
					"Click Save."
				],
				"title": "To assign a computer or server to be a DMZ server",
				"type": "step"
			}
		],
		"TITLE": "DMZ"
	},
	"dpiQoS": {
		"CONTENT": [
			{
				"content": "QoS (Quality of Service) allows you to prioritize specific devices and scenes.",
				"type": "paragraph"
			},
			{
				"content": "Devices and scenes set as high priority will run smoothly even when the network is crowded.",
				"type": "paragraph"
			},
			{
				"content": "Bandwidth Settings",
				"type": "title"
			},
			{
				"content": "Enter the exact download and upload bandwidth provided by your ISP.",
				"display": "$.DEVICE_CONFIG.supportQosDownBW",
				"type": "paragraph"
			},
			{
				"content": "Enter the exact upload bandwidth provided by your ISP.",
				"display": "!$.DEVICE_CONFIG.supportQosDownBW",
				"type": "paragraph"
			},
			{
				"content": "Entering a bandwidth that is too low or high may affect your QoS performance.",
				"type": "paragraph"
			},
			{
				"content": "Scene List",
				"type": "title"
			},
			{
				"content": "Use the apps in the prioritized scene, and you will receive a better internet experience.",
				"type": "paragraph"
			},
			{
				"content": "<strong>Note:</strong><br>When multiple scenes are used at the same time, only the scene with the highest priority will be accelerated.",
				"type": "paragraph"
			},
			{
				"content": "Boosts online gaming speeds. You can play games on Xbox, PlayStation, the Steam platform and more without lag, even when there's heavy traffic on the network.",
				"title": "Games",
				"type": "name"
			},
			{
				"content": "Ensures a better video streaming experience. You can watch YouTube, Netflix, Amazon Video and more without buffering even when there's heavy traffic on the network.",
				"title": "Streaming & Media",
				"type": "name"
			},
			{
				"content": "Ensures faster network speeds for web browsing. Twitter, Facebook, Instagram, Tumblr and more will stay fast even when there's heavy traffic on the network.",
				"title": "Social",
				"type": "name"
			},
			{
				"content": "Ensures better call quality when communicating online. You can enjoy Teams, Zoom, Webex, Slack calls and more even when there's heavy traffic on the network.",
				"title": "Online Conference",
				"type": "name"
			},
			{
				"content": "Enjoy faster network speeds for file transferring. Google Drive, iCloud, OneDrive, MEGA and more will stay fast even when there's heavy traffic on the network.",
				"title": "File Transfer",
				"type": "name"
			},
			{
				"content": "Create a custom scene and add your frequently used apps to it, then you will get a better online experience.",
				"title": "Custom",
				"type": "name"
			},
			{
				"content": "Client List",
				"type": "title"
			},
			{
				"content": "In the same scenario, these clients will be prioritized to accelerate speeds.",
				"type": "paragraph"
			}
		],
		"TITLE": "QoS"
	},
	"dslcfg": {
		"CONTENT": [
			{
				"content": "Select a DSL modulation type/annex type from the drop-down list. Do not change the default settings unless necessary.",
				"title": "DSL Modulation Type/Annex Type",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the Bit Swap feature. With bit-swapping, the router can swap bits around different channels, allowing it to robustly adapt to changing telephone line conditions.",
				"title": "Bit Swap",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the SRA (Seamless Rate Adaptation) feature that prevents ADSL data rate interference caused by the cross-talk between telephone lines.",
				"title": "SRA",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the SOS (Save Our Showtime)/ROC (Robust Overhead Channel) functions. These functions can improve the stability of a VDSL2 line by preventing dropouts due to sudden large noise bursts, ensuring reliable connections to the Internet. If your ISP implements these functions, you can enable this option to get a more stable DSL connection.",
				"display": "INCLUDE_ROC_SOS",
				"title": "SOS/ROC",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the 35b DSLAM Compatibility function. This function can solve the problem that the link rate is lower than standard caused by the use of non-standard 35b DSLAM. Note: The training time may become longer in some cases, so this function is disabled by default.",
				"display": "INCLUDE_ECONET_VDSL_35B_COMPAT",
				"title": "35b DSLAM Compatibility",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the G.INP (Impulse Noise Protection) feature that offer impulse noise protection for DSL transceivers.",
				"display": "INCLUDE_DSL_G_INP",
				"title": "G.INP",
				"type": "name"
			},
			{
				"content": "Enabling this option can reduce latency, but it may also cause network instability. If you experience instability after enabling it, please disable this option.",
				"display": "INCLUDE_GINP_LATENCY_OPTIMIZE",
				"title": "Optimize Network Latency:",
				"type": "name"
			}
		],
		"TITLE": "DSL Settings"
	},
	"eDNS0": {
		"CONTENT": [
			{
				"content": "DNS Caching will be disabled, when eDNS0 is enabled.",
				"section": "s_edns0",
				"type": "paragraph"
			}
		],
		"TITLE": "eDNS0"
	},
	"easyDiag": {
		"CONTENT": [
			{
				"content": "This page helps you with connection diagnosis. Click Start Full Diagnostic for a simultaneous diagnostic of Physical Connections, Management Service, Internet Service, and IPTV Service. You can diagnose each of them separately.",
				"type": "paragraph"
			}
		],
		"TITLE": "Connection Diagnostic"
	},
	"easyFireWall": {
		"CONTENT": [
			{
				"content": "This page allows you to enable/disable the firewall function. Firewall function allows you to add custom rules based on Firewall Level rules to block or allow certain access. For more detailed configuration, go to Advanced->Security->Firewall.",
				"type": "paragraph"
			}
		],
		"TITLE": "Firewall"
	},
	"easyLocalAccess": {
		"CONTENT": [
			{
				"content": "This feature allows local devices to access and manage the router. By default, all local devices can access and manage the router via HTTP.",
				"type": "paragraph"
			},
			{
				"content": "You can change the local ports used by your device from this page.<br />The changes you will make may cause you to have trouble accessing the device or some of the features that are working with the old settings.<br />If you're not sure, do not change the current settings.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.",
					"Keep the Port for HTTP and Port for HTTPS as the default settings.",
					"Click Save.",
					"Now you can manage the router via HTTP (http://" + ($.getdomain()) + ") or/and HTTPS (https://" + ($.getdomain()) + ")."
				],
				"title": "To change the local management settings",
				"type": "step"
			}
		],
		"TITLE": "Local Access"
	},
	"easyMode": {
		"CONTENT": [
			{
				"content": "This page allows you to change your internet connection from PPPoE to Bridge mode.Please make sure you want to change that settings.If you don't know how to use \"Bridge Mode\",please do not change the setting or else you'll be losing your internet access.",
				"type": "paragraph"
			}
		],
		"TITLE": "Easy Bridge"
	},
	"easyPortMapping": {
		"CONTENT": [
			{
				"content": "In this page, you can make port mapping easily.",
				"type": "paragraph"
			},
			{
				"content": "Note: Port Forwarding can be configured only when there is an available interface. If the external port is already used for Remote Management or CWMP, Virtual Server will not take effect.",
				"type": "paragraph"
			}
		],
		"TITLE": "Port Forwarding"
	},
	"easyRemoteAccess": {
		"CONTENT": [
			{
				"content": "The Remote Management feature allows remote devices to access and manage the router. By default, all remote devices cannot access and manage the router.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Remote Management if you want to allow Remote Management via HTTPS, or enable Remote Management and then disable Remote Management via HTTPS if you want to allow Remote Management via HTTP.",
					"Keep the Port as the default setting.",
					"Click Save.",
					"Now you can remotely manage the router via the address displayed under Manage This Router via the Address."
				],
				"title": "To set up Remote Management",
				"type": "step"
			}
		],
		"TITLE": "Remote Access"
	},
	"ecocfg": {
		"CONTENT": [
			{
				"content": "ECO Mode lowers the energy consumption of your device by temporarily reducing the performance of certain functions when your network is idle. Smart Mode allows you to have your device enter or exit ECO Mode automatically. You can also manually set ECO Mode Schedule for the device.",
				"type": "paragraph"
			},
			{
				"content": "Turn off ECO Mode.",
				"title": "Off",
				"type": "name"
			},
			{
				"content": "When turned on, the device will be in Smart Mode 24/7, without ECO Mode Schedule. Based on current user network activity and the device’s status, the device intelligently determines whether to enter ECO Mode for each function. Smart Mode greatly improves power saving while ensuring user experience.",
				"title": "Smart",
				"type": "name"
			},
			{
				"content": "In this mode, all functions of the device will run with the minimal performance to achieve the best power saving effect. You can set effective time for this mode via schedules.",
				"title": "Standby Mode",
				"type": "name"
			},
			{
				"content": "In this mode, you can adjust each function module’s performance. You can set effective time for this mode via schedules.",
				"title": "Custom Mode",
				"type": "name"
			},
			{
				"content": "You can choose functions that require turning on ECO Mode. In Smart Mode, WAN Port and 5G & 6G Network are not available for ECO Mode. In Standby Mode, the device will automatically set Wi-Fi Performance, 5G & 6G Network, WAN Port, LAN Port and LED to ECO Mode. Users are only allowed to set the energy-saving mode of USB and VoIP. In Custom Mode, users can adjust each function module’s performance.",
				"title": "Features Settings",
				"type": "name"
			},
			{
				"content": "In Standby Mode and Custom Mode, you can set a time period during which the device is in ECO Mode via schedules.",
				"title": "Effective Time",
				"type": "name"
			},
			{
				"content": "When selected, your device will be always in ECO Mode.",
				"title": "Always",
				"type": "name"
			},
			{
				"content": "Users can set ECO Mode active times for devices in ECO Mode by clicking <b>Set & Check schedule</b>. In the schedule, in units of 30 minutes, users can set ECO Mode schedule by selecting wanted time period.",
				"title": "Custom Days",
				"type": "name"
			},
			{
				"content": "The power-saving mode adopted by the device on non-schedule time when selected Custom Days. Off indicates turning off ECO Mode on non-schedule time. Smart indicates turning on Smart Mode on non-schedule time.",
				"title": "Mode on Non-schedule Time",
				"type": "name"
			},
			{
				"content": "Click this button will skip current schedule or next schedule. That is, in current schedule or next schedule, the device will adopt the powering-mode that effective for Mode on Non-schedule Time. This button will reappear when the skipped schedule ends and there is a schedule for the rest of the day or for the next day (from 0:00 AM).",
				"title": "Skip current(next) schedule",
				"type": "name"
			}
		],
		"TITLE": "ECO Mode"
	},
	"ethWan": {
		"CONTENT": [
			{
				"content": "You can set up an Internet connection and modify settings in the existing connection on this page.",
				"type": "paragraph"
			},
			{
				"content": "<br><br>Select the Internet Connection Type and enter the corresponding parameters.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "Enter the priority value provided by your internet service provider.",
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"title": "Priority (0-7)",
				"type": "name"
			},
			{
				"content": "Enter the multicast VLAN ID provided by your internet service provider.",
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"title": "Multicast VLAN (" + (INCLUDE_WAN_VLAN_ID_MIN) + " - " + (INCLUDE_WAN_VLAN_ID_MAX) + ")",
				"type": "name"
			},
			{
				"content": "Advanced Internet Config",
				"type": "title"
			},
			{
				"content": "You can enable PPPoE Internet, and set the PPPoE username prefix and suffix.",
				"type": "paragraph"
			},
			{
				"content": "When enabled, you can set the PPPoE username prefix and suffix.",
				"title": "Enable PPPoE Internet Domain",
				"type": "name"
			},
			{
				"content": "You can set the PPPoE username prefix.",
				"title": "PPPoE Username Prefix",
				"type": "name"
			},
			{
				"content": "You can set the PPPoE username suffix.",
				"title": "PPPoE Username Suffix",
				"type": "name"
			},
			{
				"content": "WAN Lock",
				"display": "$.userType == 'Admin'",
				"type": "title"
			},
			{
				"content": "When enabled, you can specify the IP range that is allowed to access the internet. If the IP obtained after the WAN dial-up is within the range, the connection can access the internet. If it is not within the range, the connection will be disabled.",
				"display": "$.userType == 'Admin'",
				"type": "paragraph"
			},
			{
				"content": "WAN Mode Config",
				"display": "INCLUDE_WAN_MODE_CONFIG == 1",
				"type": "title"
			},
			{
				"content": "Set WAN access mode ",
				"display": "INCLUDE_WAN_MODE_CONFIG == 1",
				"type": "paragraph"
			},
			{
				"content": "Select a WAN access mode, such as EWAN or DSL, Auto will detect the WAN access mode after powering on.",
				"display": "INCLUDE_WAN_MODE_CONFIG == 1",
				"title": "Select WAN Mode",
				"type": "name"
			},
			{
				"content": "Display the current type of WAN that is connected.",
				"display": "INCLUDE_WAN_MODE_CONFIG == 1",
				"title": "Connected WAN Type",
				"type": "name"
			},
			{
				"content": "Default Gateway",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"type": "title"
			},
			{
				"content": "Set the mode of default gateway for IPv4 and IPv6",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"type": "paragraph"
			},
			{
				"content": "Auto The device automatically selects the prior connection (such as Ewan and MBB , MBB is prior).",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "Created WAN connection entry name Specify a created Internet type connection as the default route.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "WAN Priority",
				"type": "name"
			},
			{
				"content": "Set the DNS lookup domain name for networking detection.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "DNS lookup",
				"type": "name"
			},
			{
				"content": "Set the IPv4 address of networking detection Ping.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "IPv4 Ping",
				"type": "name"
			},
			{
				"content": "Set the IPv6 address of networking detection Ping.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "IPv6 Ping",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Dynamic IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a DHCP server connection by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCP server from the ISP.",
				"title": "IP Address/Subnet Mask/Default Gateway",
				"type": "name"
			},
			{
				"content": "Click to get new IP parameters from the DHCP server.",
				"display": "INCLUDE_ETHERNET_MULTI_WAN == 0",
				"title": "Renew",
				"type": "name"
			},
			{
				"content": "Click to release all IP addresses assigned by the DHCP server.",
				"display": "INCLUDE_ETHERNET_MULTI_WAN == 0",
				"title": "Release",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCPv6 server from the ISP.",
				"title": "IPv6 Address/Prefix Length/IPv6 Default Gateway",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.",
						"title": "Get IP Using Unicast DHCP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Address",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					},
					{
						"content": "Enter a value into this field to specify the host name of the router.",
						"title": "Host Name",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Static IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a specific (fixed) IP address, subnet mask, default gateway, and DNS parameters by your ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP.",
				"title": "IP Address/Subnet Mask/Default Gateway/Primary DNS/Secondary DNS",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP.",
				"title": "IPv6 Address/Prefix Length/IPv6 Default Gateway/Primary DNS/Secondary DNS",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type PPPoE",
				"type": "title"
			},
			{
				"content": "Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername",
				"title": "Enable Internet Domain",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"title": "Username/Password/Confirm Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this if the IP address and Subnet Mask are assigned automatically by your ISP.",
						"title": "Dynamic IP",
						"type": "name"
					},
					{
						"content": "Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.",
						"title": "Static IP",
						"type": "name"
					}
				],
				"title": "Secondary Connection (Dynamic IP or Static IP)",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"title": "On Demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).",
						"title": "Manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "If Auto (default), the router automatically determines the authentication type used by the ISP.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.",
						"title": "PAP",
						"type": "name"
					},
					{
						"content": "If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.",
						"title": "CHAP",
						"type": "name"
					},
					{
						"content": "If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.",
						"title": "MS-CHAP",
						"type": "name"
					}
				],
				"content": "Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.",
						"title": "Service Name/Access Concentrator Name",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.",
								"type": "paragraph"
							}
						],
						"content": "The typical MTU (Maximum Transmission Unit) size for Ethernet networks is " + (window['INCLUDE_TTNET']? '1492' : '1480') + " Bytes.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.",
						"title": "Use the IP Specified by ISP",
						"type": "name"
					},
					{
						"content": "Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.",
						"title": "Echo Request Interval",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Addresses",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IPv6 addresses, enable Use the IPv6 Addresses Specified by ISP and enter the addresses into the ISP Specified IPv6 Address and ISP Specified IPv6 Gateway fields.",
						"title": "Use the IPv6 Addresses Specified by ISP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Bridge",
				"type": "title"
			},
			{
				"content": "Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.",
				"type": "paragraph"
			},
			{
				"content": "Internet Connection Type L2TP/PPTP",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"type": "title"
			},
			{
				"content": "Select this type if you connect to an L2TP/PPTP VPN Server and are provided with a username, password, and IP Address/Domain Name of the server by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "L2TP/PPTP",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "These parameters will be automatically assigned by the DHCP server from your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "IP Address/Primary DNS",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this if the IP address and Subnet Mask are assigned automatically by your ISP.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Dynamic IP",
						"type": "name"
					},
					{
						"content": "Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Static IP",
						"type": "name"
					}
				],
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Secondary Connection (Dynamic IP or Static IP)",
				"type": "name"
			},
			{
				"content": "Enter the VPN server's IP address or domain name provided by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "VPN Server IP/Domain Name",
				"type": "name"
			},
			{
				"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is 1460 Bytes(1420 for PPTP). Do not change the default MTU size unless required by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "MTU Size",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Always On",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Connect on demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button.This mode also supports the Max Idle Time function. Enter a Max Idle Time (in minutes) to specify the maximum time the Internet connection can be inactive before it is terminated. The default value is 15 minutes. If you want the Internet connection remains active at all time, enter 0 (zero).",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Connect manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"content": "MAC Clone",
				"type": "title"
			},
			{
				"content": "Select the appropriate MAC Clone method as you need.",
				"type": "paragraph"
			},
			{
				"content": "Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.",
				"title": "Do NOT Clone MAC Address",
				"type": "name"
			},
			{
				"content": "Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.",
				"title": "Clone Current Computer MAC Address",
				"type": "name"
			},
			{
				"content": "Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.",
				"title": "Use Custom MAC Address",
				"type": "name"
			},
			{
				"content": "Interface Binding",
				"type": "title"
			},
			{
				"content": "Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.",
				"type": "paragraph"
			},
			{
				"content": "Flow Control",
				"display": "INCLUDE_FLOW_CONTROL",
				"type": "title"
			},
			{
				"content": "With this option enabled, when a device gets overloaded it will send a PAUSE frame to notify the peer device to stop sending data for a specified period of time, thus avoiding the packet loss caused by congestion.",
				"display": "INCLUDE_FLOW_CONTROL",
				"type": "paragraph"
			}
		],
		"TITLE": "Internet Setup"
	},
	"firewall": {
		"CONTENT": [
			{
				"content": "SPI (Stateful Packet Inspection) Firewall prevents cyber attacks and validates the traffic that is passing through the router based on the protocol. By default, this feature is enabled.",
				"display": "INCLUDE_FIREWALL_LEVEL == 0",
				"section": "s_spi_firewal",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "High-level firewall allows outgoing HTTP, HTTPS, SMTP, POP3, IMAP, and SSH service connections, and silently drops unknown incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1",
						"section": "s_firewall_level",
						"title": "High",
						"type": "name"
					},
					{
						"content": "Medium-level firewall allows all outgoing connections, and silently drops unknown incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1",
						"section": "s_firewall_level",
						"title": "Medium",
						"type": "name"
					},
					{
						"content": "Low-level firewall allows all outgoing connections and incoming connections.",
						"display": "INCLUDE_FIREWALL_LEVEL == 1",
						"section": "s_firewall_level",
						"title": "Low",
						"type": "name"
					}
				],
				"content": "",
				"display": "INCLUDE_FIREWALL_LEVEL == 1",
				"section": "s_spi_firewal",
				"type": "paragraph"
			},
			{
				"content": "Firewall Rule",
				"section": "s_firewall_rule",
				"type": "title"
			},
			{
				"content": "Firewall Rule allows you to add custom rules based on Firewall Level rules to block or allow certain access. These rules can be configured for the following options: internal device, external device, protocol, effective time, interface, direction, and action.",
				"section": "s_firewall_rule",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On Service Filtering.",
					"Click Add.",
					"Select the type of service and the options will be automatically filled in. If the type of service you want is not listed, select \"Custom\" and enter the information manually.",
					"Select the internal host and external host to be restricted, which can be specified by IP address/MAC address and URL keyword.",
					"Click the <span class=\"table-grid-icon clock-icon\"></span> icon to specify the time when the rule takes effect.",
					"Select the protocol, interface, direction and action.",
					"Enable this entry.",
					"Click OK."
				],
				"section": "s_firewall_rule",
				"title": "To add an entry:",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the <span class=\"table-grid-icon enable-icon\"></span> icon.",
				"section": "s_firewall_rule",
				"type": "paragraph"
			}
		],
		"TITLE": "" + ((INCLUDE_FIREWALL_LEVEL == 1) ? 'Security Level' : 'Firewall' ) + ""
	},
	"folderSharing": {
		"CONTENT": [
			{
				"content": "This feature allows you to share USB storage devices among different clients in the local area network or through the Internet.",
				"type": "paragraph"
			},
			{
				"content": "Sharing Account",
				"section": "s_sharing_account",
				"type": "title"
			},
			{
				"content": "You can either select <b>Use Default Account</b> to login to the shared files and folders or <b>Use New Account</b> and enter the following to create a new user account.",
				"section": "s_sharing_account",
				"title": "Account",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "The usename should be up to 15 characters containing letters, numbers and/or underline strings. These fields are case-sensitive.",
						"section": "s_sharing_account",
						"title": "Username",
						"type": "name"
					},
					{
						"content": "The password must consist of letters, numbers, and special characters, including at least two of types. It's length must be " + (INCLUDE_MIN_PASSWD_LEN) + " to 32 and it cannot contain spaces " + (window['INCLUDE_NO_CONSECUTIVE_SAME_CHAR'] ? 'or consecutive same characters.' : '.') + "",
						"section": "s_sharing_account",
						"title": "Password",
						"type": "name"
					}
				],
				"section": "s_sharing_account",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "Click <b>Save</b> to save the account settings.",
				"section": "s_sharing_account",
				"type": "paragraph"
			},
			{
				"content": "Sharing Settings",
				"section": "s_sharing_settings",
				"type": "title"
			},
			{
				"content": "Displays the name used to access the connected USB storage device.",
				"section": "s_sharing_settings",
				"title": "Network/Media Server Name",
				"type": "name"
			},
			{
				"content": "Select the checkbox(es) to enable the corresponding access method(s).",
				"section": "s_sharing_settings",
				"title": "Enable",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this option to allow users on your network to view photos, play music, and watch movies on your shared UBS storage device from DLNA-supported devices such as computers, mobile devices, and game consoles (PS2/3).",
						"display": "INCLUDE_USB_MEDIA_SERVER",
						"section": "s_sharing_settings",
						"title": "Media Server",
						"type": "name"
					},
					{
						"content": "Select this option to allow users on your network to access the shared contents via the address shown under the Access Address column.",
						"section": "s_sharing_settings",
						"title": "Network Neighborhood",
						"type": "name"
					},
					{
						"content": "Select this option to enable the FTP server feature that allows FTP clients and users on your network to access the USB storage device via the FTP address shown under the Access Address column. To change the FTP server's port, enter a new port number and click <b>Save</b> to apply the changes.",
						"section": "s_sharing_settings",
						"title": "FTP",
						"type": "name"
					},
					{
						"content": "Select this option to allow FTP clients and users to remotely access, download and upload files to the shared USB storage device through FTP over the Internet.",
						"section": "s_sharing_settings",
						"title": "FTP (Via Internet)",
						"type": "name"
					},
					{
						"content": "Select this option to enable the http access method that allows clients and users on your network to access the USB storage device via a browser with the http address shown under the Address column. To change the http server's port, enter a new port number and click <b>Save</b> to apply the changes.",
						"display": "INCLUDE_STORAGE_HTTP_SERVICE",
						"section": "s_sharing_settings",
						"title": "HTTP",
						"type": "name"
					},
					{
						"content": "Select this option to allow http clients and users to remotely access, download and upload files to the shared USB storage device through http over the Internet.",
						"display": "INCLUDE_STORAGE_HTTP_SERVICE",
						"section": "s_sharing_settings",
						"title": "HTTP (Via Internet)",
						"type": "name"
					},
					{
						"content": "Select this option to enable the https access method that allows clients and users on your network to access the USB storage device via a browser with the https address shown under the Address column. To change the https server's port, enter a new port number and click <b>Save</b> to apply the changes.",
						"display": "INCLUDE_STORAGE_HTTP_SERVICE",
						"section": "s_sharing_settings",
						"title": "HTTPS",
						"type": "name"
					},
					{
						"content": "Select this option to allow https clients and users to remotely access, download and upload files to the shared USB storage device through https over the Internet.",
						"display": "INCLUDE_STORAGE_HTTP_SERVICE",
						"section": "s_sharing_settings",
						"title": "HTTPS (Via Internet)",
						"type": "name"
					}
				],
				"content": "There are four methods to access the shared USB storage device.",
				"section": "s_sharing_settings",
				"title": "Access Method",
				"type": "name"
			},
			{
				"content": "Displays the address used to access the shared USB storage device.",
				"section": "s_sharing_settings",
				"title": "Access Address",
				"type": "name"
			},
			{
				"content": "Displays the port number of the FTP server.",
				"section": "s_sharing_settings",
				"title": "Port",
				"type": "name"
			},
			{
				"content": "Folder Sharing",
				"section": "s_folder_sharing",
				"type": "title"
			},
			{
				"content": "This function allows you to customize how to share content on the USB storage device.",
				"section": "s_folder_sharing",
				"type": "paragraph"
			},
			{
				"content": "Toggle On to share all files and folders or Off to only share the selected folders.",
				"section": "s_folder_sharing",
				"title": "Share All",
				"type": "name"
			},
			{
				"content": "Toggle On to enable authentication which requires the users to enter a valid username and password to access all the shared folders.",
				"section": "s_folder_sharing",
				"title": "Enable Authentication",
				"type": "name"
			},
			{
				"content": [
					"Disable Share All and click Add.",
					"Select the folder to share in the Volume Name drop-down list.",
					"Click Browse and select the path to the folder to be shared.",
					"Specify a name for the folder as you like in the Folder Name field.",
					{
						"children": [
							{
								"content": "Enable Authentication Select the checkbox to enable authentication for this folder sharing, and you will be required to use a username and password to access the folder.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							},
							{
								"content": "Enable Write Access If you select this checkbox, network clients can modify this folder.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							},
							{
								"content": "Enable Media Sharing Select this checkbox to enable media sharing for this folder, and you can view photos, play music and watch movies stored in this folder directly from DLNA-supported devices.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							}
						],
						"content": "Decide the way you share the folder",
						"section": "s_folder_sharing",
						"type": "paragraph"
					},
					"Click Save."
				],
				"section": "s_folder_sharing",
				"title": "To share a new folder",
				"type": "step"
			},
			{
				"content": "Note <br>1. The router can share eight volumes at most. You can click the bulb icon on the page to detach the corresponding volume you do not need to share. <br>2. For the comprehensive guide, please refer to the User Guide on the product's support page.",
				"section": "s_folder_sharing",
				"type": "paragraph"
			}
		],
		"TITLE": "USB Storage Device"
	},
	"gameAcc": {
		"CONTENT": [
			{
				"content": "Game Acceleration allows you to manage the traffic priority, and minimizes network congestion for your game devices.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable <b>QoS</b>. Then enter the upload and download bandwidths provided by your ISP.",
					"Find your desired device in the Device Priority list, and prioritize the device using the <b>button</b>."
				],
				"display": "$.DEVICE_CONFIG.supportQosDownBW",
				"title": "To Manage Game Acceleration for the Network",
				"type": "step"
			},
			{
				"content": [
					"Enable <b>QoS</b>. Then enter the upload bandwidth provided by your ISP.",
					"Find your desired device in the Device Priority list, and prioritize the device using the <b>button</b>."
				],
				"display": "!$.DEVICE_CONFIG.supportQosDownBW",
				"title": "To Manage Game Acceleration for the Network",
				"type": "step"
			},
			{
				"content": "All online activities are given equal priority on your network.",
				"title": "Standard",
				"type": "name"
			},
			{
				"content": "Boosts online gaming speeds. You can play games on Xbox, PlayStation, the Steam platform and more without lag, even when there's heavy traffic on the network.",
				"title": "Games",
				"type": "name"
			},
			{
				"content": "Ensures a better video streaming experience. You can watch YouTube, Netflix, Amazon Video and more without buffering even when there's heavy traffic on the network.",
				"title": "Streaming & Media",
				"type": "name"
			},
			{
				"content": "Ensures faster network speeds for web browsing. Twitter, Facebook, Instagram, Tumblr and more will stay fast even when there's heavy traffic on the network.",
				"title": "Social",
				"type": "name"
			},
			{
				"content": "Ensures better call quality when communicating online. You can enjoy Teams, Zoom, Webex, Slack calls and more even when there's heavy traffic on the network.",
				"title": "Online Conference",
				"type": "name"
			},
			{
				"content": "Enjoy faster network speeds for file transferring. Google Drive, iCloud, OneDrive, MEGA and more will stay fast even when there's heavy traffic on the network.",
				"title": "File Transfer",
				"type": "name"
			},
			{
				"content": "Allows you to manually set the priority of each online activity type.",
				"title": "Custom",
				"type": "name"
			},
			{
				"content": "Device Priority",
				"type": "title"
			},
			{
				"content": "Displays QoS priority info.",
				"type": "paragraph"
			},
			{
				"content": "Displays the type of the online devices.",
				"title": "Type",
				"type": "name"
			},
			{
				"content": "Displays the basic info of the online devices, including hostname, MAC address, and client IP address.",
				"title": "Information",
				"type": "name"
			},
			{
				"content": "Displays the real-time network speed of the online devices, including the upload and download speeds.",
				"title": "Real-time Rate",
				"type": "name"
			},
			{
				"content": "View and manage the priority of the online devices.",
				"title": "Device Priority",
				"type": "name"
			},
			{
				"content": "View and manage the device priority schedule and the remained time of online devices.",
				"title": "Timing",
				"type": "name"
			},
			{
				"content": "<b>Note</b><br>To make <b>Device Priority</b> take effect, you need to enable QoS first.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game Acceleration"
	},
	"gameDetec": {
		"CONTENT": [
			{
				"content": "Test ping to video game servers in real time to improve your gaming experience. All game titles, logos, and brands are the property of their respective owners. Use of these titles, logos, and brands does not imply endorsement.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game Detector"
	},
	"gamePanel": {
		"CONTENT": [
			{
				"content": "Displays gaming info on this page. Click each overview graph for the details.",
				"type": "paragraph"
			},
			{
				"content": "Displays the real-time network traffic of the router's WAN, including upload and download speeds.",
				"title": "Network Traffic",
				"type": "name"
			},
			{
				"content": "Displays the real-time performance of the router, including the CPU load, memory usage, and CPU core number.",
				"title": "Performance",
				"type": "name"
			},
			{
				"content": "Game Dashboard",
				"type": "title"
			},
			{
				"content": "Note: You can set up appropriate game boosting features based on your needs. <br> 1. For PC games, it is recommended to set up Game LAN Port, Game Application Boost, and Game Server Acceleration. <br> 2. For game consoles, it is recommended to set up Game LAN Port, and Game Virtual Servers. <br> 3. For mobile games, it is recommended to set up Game Application Boost. <br> 4. Game LAN Port takes effect only when the gaming device is properly connected to the router via a wired connection. <br> 5. If you have multiple gaming devices, you can go to Game Center > Game Acceleration and turn on Device Priority to prioritize internet traffic for all of them.",
				"title": "Configuration Guidelines",
				"type": "name"
			},
			{
				"content": "Displays accelerating games. Click a game to see each device’s name and IP Address.",
				"title": "Boosting Games",
				"type": "name"
			},
			{
				"content": "Displays accelerating devices and total number of devices. Click a device to see the device name, IP Address, MAC Address and real-time upload and download speed. Click <b>+ New</b>, and jump to Game Acceleration to manage devices.",
				"title": "Boosting Devices",
				"type": "name"
			}
		],
		"TITLE": "Game Panel"
	},
	"gamePort": {
		"CONTENT": [
			{
				"content": "View and manage your router's physical game port on this page.",
				"type": "paragraph"
			},
			{
				"content": "<b>Note</b><br>Devices connected to the router's physical game port will be automatically prioritized. This function is based on QoS, please enable QoS first.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game LAN Port"
	},
	"gameStat": {
		"CONTENT": [
			{
				"content": "Displays statistics for recently played games. Click a game to display each device’s traffic, start time, and duration, as well as the total traffic and time consumed by all devices in the game.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game Statistic"
	},
	"gre": {
		"CONTENT": [
			{
				"content": "The GRE (Generic Routing Encapsulation) Tunnel feature allows you to establish a GRE tunnel to another network or host, and the tunnel will encapsulate the data using GRE protocol.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Set a remote endpoint to create a GRE Tunnel.",
					"(Optional) Set a static routing for this GRE Tunnel.",
					"Click OK to save."
				],
				"title": "To add a new GRE Tunnel:",
				"type": "step"
			}
		],
		"TITLE": "GRE Tunnel"
	},
	"group": {
		"CONTENT": [
			{
				"content": "Virtual LAN (VLAN) is a group of devices on one or more LANs that are configured so that they can communicate as if they were attached to the same LAN. Because VLANs are based on logical instead of physical connections, it is very flexible for user/host management, bandwidth allocation and resource optimization.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the Virtual LAN feature.",
				"title": "Enable VLAN",
				"type": "name"
			},
			{
				"content": "The table displays details of all configured VLANs.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Create a group name.",
					"Select available LAN interface(s) for the new group.",
					"Select the available WAN interface(s) for the new group.",
					"Select <b>Enable Group Isolation</b> if you want to isolate this group from your network. Devices within this group will be able to communicate with each other but not with the devices from other groups. This option is disabled by default.",
					"Click <b>Save</b>."
				],
				"title": "To add a new interface group",
				"type": "step"
			}
		],
		"TITLE": "Interface Grouping"
	},
	"internetLock": {
		"CONTENT": [
			{
				"content": "When enabled, you can specify the DNS used to lock the Internet. If the DNS obtained after the WAN dial-up is the specified DNS server, the device is allowed to connect to the internet; otherwise, it is not allowed to connect.",
				"display": "$.userType == 'Admin'",
				"type": "paragraph"
			}
		],
		"TITLE": "Internet Lock"
	},
	"iotNetwork": {
		"CONTENT": [
			{
				"content": "Create a dedicated wireless network for your IoT devices (e.g. smart lights, security cameras) to enable centralized management and network isolation for improved security.",
				"type": "paragraph"
			},
			{
				"content": "Tap the respective button to enable the IoT network on the 2.4GHz or 5GHz band.",
				"title": "Band: 2.4GHz / 5GHz",
				"type": "name"
			},
			{
				"content": "Toggle the switch to activate the IoT network.",
				"title": "Enable",
				"type": "name"
			},
			{
				"content": "Either use the default IOT SSID or create a new name (up to 32 characters).",
				"title": "Network Name (SSID)",
				"type": "name"
			},
			{
				"content": "Select this checkbox if you want to hide the IOT SSID from the Wi-Fi network list.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "No password protection. High security risk. Not recommended.",
						"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Security off':'No Security') + "",
						"type": "name"
					},
					{
						"content": "For legacy devices. Lower security, limits speed and disables WPS.",
						"title": "WPA-PSK + WPA2-PSK",
						"type": "name"
					},
					{
						"content": "High security and wide compatibility. Standard for most scenarios.",
						"title": "WPA2-PSK [AES]",
						"type": "name"
					}
				],
				"content": "Select an encryption mode to protect your wireless network. The default WPA2+WPA3 mixed mode is recommended for balanced security and compatibility.",
				"title": "Security ",
				"type": "name"
			},
			{
				"content": "Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).",
				"title": "Password",
				"type": "name"
			}
		],
		"TITLE": "IoT Network"
	},
	"ipPassthrough": {
		"CONTENT": [
			{
				"content": "DHCP and firewall will fail after opening IP Passthrough function.",
				"title": "IP Passthrough Switch",
				"type": "name"
			},
			{
				"content": "Assign the obtained IP address to the specified device connected to the port you choose.",
				"title": "Specified Port",
				"type": "name"
			},
			{
				"content": "Assign the obtained IP address to the specified MAC device.",
				"title": "Specified MAC",
				"type": "name"
			}
		],
		"TITLE": "IP Passthrough"
	},
	"ipsec": {
		"CONTENT": [
			{
				"content": "With IPSec VPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"content": "Dead Peer Detection (DPD) is a method of detecting a dead Internet Key Exchange (IKE) peer. DPD is used to reclaim the lost resources in case a peer is found dead and it is also used to perform IKE peer failover. Toggle On to enable the Dead Peer Detection feature.",
				"title": "Dead Peer Detection",
				"type": "name"
			},
			{
				"content": "The table displays information of all configured IPSec VPNs on the router.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					{
						"children": [
							{
								"content": "Enter a name for the IPSec VPN connection.",
								"title": "IPSec Connection Name",
								"type": "name"
							},
							{
								"content": "Select the IP protocol of the ipsec VPN.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "IP Protocol",
								"type": "name"
							},
							{
								"content": "Enter the destination gateway IP address which is the public WAN IP or Domain Name of the remote VPN server endpoint.",
								"display": "!window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "Remote IPSec Gateway Address (URL)",
								"type": "name"
							},
							{
								"content": "Enter the destination gateway IP address(ipv4/ipv6) which is the public WAN IP or Domain Name of the remote VPN server endpoint.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "Remote IPSec Gateway Address (URL)",
								"type": "name"
							},
							{
								"content": "Select Subnet Address if you want the whole LAN to join the VPN network, or select Single Address if you want a single IP to join the VPN network.",
								"title": "Tunnel access from local IP addresses",
								"type": "name"
							},
							{
								"content": "Enter the IP address of your LAN.",
								"display": "!window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "IP Address for VPN",
								"type": "name"
							},
							{
								"content": "Enter the IP address(ipv4/ipv6) of your LAN.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "IP Address for VPN",
								"type": "name"
							},
							{
								"content": "Enter the subnet mask of your LAN.",
								"title": "Subnet Mask",
								"type": "name"
							},
							{
								"content": "Enter the ipv6 address prefix length.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "Site Prefix Length",
								"type": "name"
							},
							{
								"content": "Select Subnet Address if you want the whole remote LAN to join the VPN network, or select Single Address if you want a single IP to join the VPN network.",
								"title": "Tunnel access from remote IP addresses",
								"type": "name"
							},
							{
								"content": "Enter the IP address of the remote LAN.",
								"display": "!window['INCLUDE_IPV6'] || !window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "IP Address for VPN",
								"type": "name"
							},
							{
								"content": "Enter the IP address(ipv4/ipv6) of the remote LAN.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "IP Address for VPN",
								"type": "name"
							},
							{
								"content": "Enter the subnet mask of the remote LAN.",
								"title": "Subnet Mask",
								"type": "name"
							},
							{
								"content": "Enter the ipv6 address prefix length.",
								"display": "window['INCLUDE_IPV6'] && window['INCLUDE_IPSEC_STRONGSWAN']",
								"title": "Site Prefix Length",
								"type": "name"
							},
							{
								"content": "Select Auto (IKE) or Manual to be used to authenticate IPSec peers.",
								"title": "Key Exchange Method",
								"type": "name"
							},
							{
								"content": "Select Pre-Shared Key (recommended).",
								"display": "!window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']",
								"title": "Authentication Method",
								"type": "name"
							},
							{
								"content": "Select Public Key (recommended).",
								"display": "window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']",
								"title": "Authentication Method",
								"type": "name"
							},
							{
								"content": "Create a pre-shared key to be used for authentication.",
								"title": "Pre-Shared Key",
								"type": "name"
							},
							{
								"content": "Create a public key signatures to be used for authentication.",
								"display": "window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']",
								"title": "Public Key (X.509 Certificate)",
								"type": "name"
							},
							{
								"content": "Download the local CA certificate file, and import into the remote DUT.",
								"display": "window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']",
								"title": "Local CA Certificate",
								"type": "name"
							},
							{
								"content": "Upload the remote CA certificate file.",
								"display": "window['INCLUDE_IPSEC_STRONGSWAN_PUBKEY']",
								"title": "Remote CA Certificate",
								"type": "name"
							},
							{
								"content": "Select Enable (or Disable) the Perfect Forward Secrecy (PFS) as an additional security protocol for the pre-shared key.",
								"title": "Perfect Forward Secrecy",
								"type": "name"
							}
						],
						"content": "Configure the parameters according to the following explanation.",
						"type": "paragraph"
					},
					{
						"children": [
							{
								"content": "==Phase 1==",
								"type": "title2"
							},
							{
								"content": "Select <b>Main</b> to configure the standard negotiation parameters for IKE phase1. Select <b>Aggressive</b> to configure IKE Phase 1 of the VPN Tunnel to carry out negotiation in a shorter amount of time. (Not Recommended as it is less secure.)",
								"title": "Mode",
								"type": "name"
							},
							{
								"content": "Select the local Identifier type for IKE negotiation. Local WAN IP uses an IP address as the identifier in IKE negotiation. FQDN (Fully Qualified Domain Name) uses a username as the identifier.",
								"title": "Local Identifier Type",
								"type": "name"
							},
							{
								"content": "The local identifier will be auto-populated if <b>Local WAN IP</b> is selected. If <b>FQDN</b> is selected, enter a username of the local device to be used as the indentifier for IKE negotiation.",
								"title": "Local Identifier",
								"type": "name"
							},
							{
								"content": "Select the remote Identifier type for IKE negotiation. Remote WAN IP uses an IP address as the identifier in IKE negotiation. FQDN uses a username as the identifier.",
								"title": "Remote Identifier Type",
								"type": "name"
							},
							{
								"content": "The remote gateway IP address will be auto-populated if <b>Remote WAN IP</b> is selected. If <b>FQDN</b> is selected, enter a username of the remote peer to be used as the identifier for IKE negotiation.",
								"title": "Remote Identifier",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "DES (Data Encryption Standard) encrypts a 64-bit block of plain text with a 56-bit key.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "DES",
										"type": "name"
									},
									{
										"content": "Triple DES, encrypts a plain text with 168-bit key.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "3DES",
										"type": "name"
									}
								],
								"content": "Select one of the following encryption algorithm for IKE negotiation.",
								"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
								"title": "Encryption Algorithm",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "Uses the AES algorithm and 128-bit key for encryption.",
										"title": "AES128",
										"type": "name"
									},
									{
										"content": "Uses the AES algorithm and 192-bit key for encryption.",
										"title": "AES192",
										"type": "name"
									},
									{
										"content": "Uses the AES algorithm and 256-bit key for encryption.",
										"title": "AES256",
										"type": "name"
									}
								],
								"content": "Select one of the following encryption algorithm for IKE negotiation. All AES algorithms are based on AES_CBC.",
								"display": "window['INCLUDE_SEC_IPSEC_ALGO']",
								"title": "Encryption Algorithm",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "MD5 (Message Digest Algorithm) takes a message of arbitrary length and generates a 128-bit message digest.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "MD5",
										"type": "name"
									},
									{
										"content": "SHA1 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a 160-bit message digest.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "SHA1",
										"type": "name"
									},
									{
										"content": "SHA2 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a message digest of at least 256 bits.",
										"display": "window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "SHA2",
										"type": "name"
									}
								],
								"content": "Select one of the following integrity algorithm for IKE negotiation.",
								"title": "Integrity Algorithm",
								"type": "name"
							},
							{
								"content": "Select the Diffie-Hellman group to be used in key negotiation Phase 1. The Diffie-Hellman Group sets the strength of the algorithm in bits.",
								"title": "Diffie-Hellman Group for Key Exchange",
								"type": "name"
							},
							{
								"content": "Enter the period of time (in seconds) to pass before establishing a new IPSec security association (SA) with the remote endpoint. The default value is 3600.",
								"title": "Key Lifetime",
								"type": "name"
							},
							{
								"content": "==Phase 2==",
								"type": "title2"
							},
							{
								"children": [
									{
										"content": "DES (Data Encryption Standard) encrypts a 64-bit block of plain text with a 56-bit key.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "DES",
										"type": "name"
									},
									{
										"content": "Triple DES, encrypts a plain text with 168-bit key.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "3DES",
										"type": "name"
									}
								],
								"content": "Select one of the following encryption algorithm for IKE negotiation.",
								"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
								"title": "Encryption Algorithm",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "Uses the AES algorithm and 128-bit key for encryption.",
										"title": "AES128",
										"type": "name"
									},
									{
										"content": "Uses the AES algorithm and 192-bit key for encryption.",
										"title": "AES192",
										"type": "name"
									},
									{
										"content": "Uses the AES algorithm and 256-bit key for encryption.",
										"title": "AES256",
										"type": "name"
									}
								],
								"content": "Select one of the following encryption algorithm for IKE negotiation. All AES algorithms are based on AES_CBC.",
								"display": "window['INCLUDE_SEC_IPSEC_ALGO']",
								"title": "Encryption Algorithm",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "MD5 (Message Digest Algorithm) takes a message of arbitrary length and generates a 128-bit message digest.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "MD5",
										"type": "name"
									},
									{
										"content": "SHA1 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a 160-bit message digest.",
										"display": "!window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "SHA1",
										"type": "name"
									},
									{
										"content": "SHA2 (Secure Hash Algorithm) takes a message less than 2^64 (2 to the power of 64) in bits and generates a message digest of at least 256 bits.",
										"display": "window['INCLUDE_SEC_IPSEC_ALGO']",
										"title": "SHA2",
										"type": "name"
									}
								],
								"content": "Select one of the following integrity algorithm for IKE negotiation.",
								"title": "Integrity Algorithm",
								"type": "name"
							},
							{
								"content": "Select the Diffie-Hellman group to be used in key negotiation Phase 2. The Diffie-Hellman Group sets the strength of the algorithm in bits.",
								"title": "Diffie-Hellman Group for Key Exchange",
								"type": "name"
							},
							{
								"content": "Enter the period of time (in seconds) to pass before establishing a new IPSec security association (SA) with the remote endpoint. The default value is 3600.",
								"title": "Key Lifetime",
								"type": "name"
							}
						],
						"content": "Configure the advanced settings according to the following explanation. We recommend that you keep the default settings. If you want to change these settings, make sure that both VPN server endpoints use the same Encryption Algorithm, Integrity Algorithm, Diffie-Hellman Group and Key Lifetime in both phase1 and phase2.",
						"type": "paragraph"
					},
					"Click Save."
				],
				"title": "To establish an IPSec VPN",
				"type": "step"
			},
			{
				"content": "Note For the comprehensive guide, please refer to the User Guide on the product's support page.",
				"type": "paragraph"
			}
		],
		"TITLE": "IPSec VPN"
	},
	"iptv": {
		"CONTENT": [
			{
				"content": "The IPTV (Internet Protocol Television) feature allows you to use IPTV service when you buy one. You can specify a LAN port for IPTV to separate IPTV from Internet surfing, guaranteeing you a high quality of video streaming and a high speed of Internet surfing.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable IPTV.",
					"Select the DSL Modulation Type according to your network environment.",
					"Specify a LAN port for IPTV connection and connect the set-top box to this port.",
					"If you select VDSL modulation type, enable VLAN and set the VLAN ID. If you select ADSL, fill in the PVC parameters (VPI and VCI). Both VLAN ID and PVC parameters are provided by your IPTV service provider.",
					"Click Save."
				],
				"title": "To set up IPTV",
				"type": "step"
			},
			{
				"content": "Note Configurations needed on the router is done now! You may need other configurations on your set-top box before enjoying your TV.",
				"type": "paragraph"
			}
		],
		"TITLE": "IPTV Settings"
	},
	"ipv6Firewall": {
		"CONTENT": [
			{
				"content": "IPv6 Firewall protects your IPv6 network by preveting access from the internet. However, when you are hosting a service, such as a file sharing server in your local network, you can choose to allow access to the server from the internet by adding entries on this page. This feature is available only when you've set up an IPv6 connection.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select an interface name from the drop-down list. Interface names are names of the internet connections you have set up.",
					"Click View Existing Applications to select a service from the list to automatically populate the  Port field with an propriate port number. It is recommended to keep the default Port if you are unsure about which one to use. If the service is not listed, manually enter the Service Type and the Port number (e.g., 21 or 21-25).",
					"select the local host device running the service. Enter its global IPv6 address in the Global IPv6 Address field.",
					"Select a protocol for the service from the drop-down list.",
					"Select Enable This Entry.",
					"Click OK."
				],
				"title": "To add an entry",
				"type": "step"
			},
			{
				"content": "1. If you want to disable this entry, click the Bulb icon.<br>2. If the local host device hosts more than one type of available service, you need to create a rule for each service. Please note that ports should NOT be used by multiple services.",
				"title": "Note",
				"type": "paragraph"
			}
		],
		"TITLE": "IPv6 Firewall"
	},
	"ipv6Tunnel": {
		"CONTENT": [
			{
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv6 Tunnel.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"children": [
					{
						"children": [
							{
								"content": "Select a WAN connection from the drop-down list. Only the connected and non-bridging IPv6 connection are shown here.",
								"title": "WAN Connection",
								"type": "name"
							},
							{
								"content": "Select a configuration type for DS-Lite mechanism. Select <b>Auto</b> to obtain the Remote IPv6 Address automatically or <b>Manual</b> to enter the IPv6 information provided by your ISP.",
								"title": "Configuration Type",
								"type": "name"
							},
							{
								"content": "Enter the IPv6 address of the remote node.",
								"title": "Remote IPv6 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select a WAN connection from the drop-down list. Only the connected and non-bridging IPv4 connection are shown here.",
								"title": "WAN Connection",
								"type": "name"
							},
							{
								"content": "Select a configuration type for 6rd mechanism. Select <b>Auto</b> to obtain the following parameters automatically or <b>Manual</b> to enter the 6rd information provided by your ISP. If you select <b>Auto</b>, make sure that a Dynamic IP connection is selected under the <b>WAN Connection</b>.",
								"title": "Configuration Type",
								"type": "name"
							},
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select a WAN connection from the drop-down list.",
								"title": "WAN Connection",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					}
				],
				"content": "Select one of the mechanisms below for IPv6 Tunneling",
				"title": "Tunneling Mechanism",
				"type": "name"
			}
		],
		"TITLE": "IPv6 Tunnel"
	},
	"iqosSettings": {
		"CONTENT": [
			{
				"content": "QoS (Quality of service) allows you to specify the priority of traffic and minimizes the impact of network congestion.",
				"type": "paragraph"
			},
			{
				"content": "To set up QoS for the network",
				"type": "title"
			},
			{
				"content": [
					"Enable <b>QoS</b>.",
					"Choose the <b>Line Type</b> of your router’s internet connection.",
					"" + (window['INCLUDE_WISP_DE']?'Enter the upload bandwidths provided by your ISP.':'Enter the upload and download bandwidths provided by your ISP.') + "",
					"(Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.",
					"(Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.",
					"Save the settings."
				],
				"display": "!window['INCLUDE_VOIP'] && $.DEVICE_CONFIG.supportQosDownBW",
				"title": "",
				"type": "step"
			},
			{
				"content": [
					"Enable <b>QoS</b>.",
					"Choose the <b>Line Type</b> of your router’s internet connection.",
					"" + (window['INCLUDE_WISP_DE']?'Enter the upload bandwidths provided by your ISP.':'Enter the upload and download bandwidths provided by your ISP.') + "",
					"(Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.",
					"(Optional) Enable <b>VoIP QoS</b>, VoIP packets will be transferred in high priority.",
					"(Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.",
					"Save the settings."
				],
				"display": "window['INCLUDE_VOIP'] && $.DEVICE_CONFIG.supportQosDownBW",
				"title": "",
				"type": "step"
			},
			{
				"content": [
					"Enable <b>QoS</b>.",
					"Choose the <b>Line Type</b> of your router’s internet connection.",
					"Enter the upload bandwidth provided by your ISP.",
					"(Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.",
					"(Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.",
					"Save the settings."
				],
				"display": "!window['INCLUDE_VOIP'] && !$.DEVICE_CONFIG.supportQosDownBW",
				"title": "",
				"type": "step"
			},
			{
				"content": [
					"Enable <b>QoS</b>.",
					"Choose the <b>Line Type</b> of your router’s internet connection.",
					"Enter the upload bandwidth provided by your ISP.",
					"(Optional) Enable <b>IPTV QoS</b>, then set the priority and reserved bandwidth of IPTV traffic.",
					"(Optional) Enable <b>VoIP QoS</b>, VoIP packets will be transferred in high priority.",
					"(Optional) Click <b>Advanced</b> and arrange the sliders to set the bandwidth percentage of each priority.",
					"Save the settings."
				],
				"display": "window['INCLUDE_VOIP'] && !$.DEVICE_CONFIG.supportQosDownBW",
				"title": "",
				"type": "step"
			},
			{
				"content": "To set up QoS for a specific device",
				"type": "title"
			},
			{
				"content": [
					"In the <b>QoS Rule List</b> table, choose a priority section and click <b>Add</b>.",
					"In the QoS Rule window, click View Existing Devices and choose a device, then click OK to add it to the rule."
				],
				"title": "",
				"type": "step"
			},
			{
				"content": "Now, traffic from the specified device will be granted the corresponding priority.",
				"type": "paragraph"
			}
		],
		"TITLE": "QoS"
	},
	"lanAP": {
		"CONTENT": [
			{
				"content": "The unique physical address of the router.",
				"title": "MAC Address",
				"type": "name"
			},
			{
				"content": "The way to configure the AP's IP address. You can configure it manually(Static IP) or automatically(Smart DHCP). The IP parameters cannot be configured if you chosen Smart DHCP.",
				"title": "Address Type",
				"type": "name"
			},
			{
				"content": "Keeps the AP's default IP address (192.168.0.254) or enter a new one. This IP address can be used to log in to the AP's web management page.",
				"title": "LAN IP",
				"type": "name"
			},
			{
				"content": "Select an assigned identifier used by the LAN port to route Internal and External traffic from the drop-down list or enter a new subnet mask format. The default value is 255.255.255.0.",
				"title": "Subnet Mask",
				"type": "name"
			}
		],
		"TITLE": "LAN"
	},
	"ledSchedule": {
		"CONTENT": [
			{
				"content": "Select Current LED Brightness.",
				"display": "window['INCLUDE_LED_BRIGHTNESS']",
				"section": "s_brightness_settings",
				"type": "paragraph"
			},
			{
				"content": "Once Night Mode is enabled, the LEDs will be off during the specified period everyday without affecting the router's performance.",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Enable.",
					"Specify a time period when the LEDs will be off.",
					"Click Save."
				],
				"title": "To enable Night Mode",
				"type": "step"
			}
		],
		"TITLE": "LED Control"
	},
	"log": {
		"CONTENT": [
			{
				"content": "The System Log displays the most recent activities of the router. The table consists of the type, level and log content of the system logs which can be filtered to be viewed. You can also save the system logs to the local computer or send them to a remote server.",
				"type": "paragraph"
			},
			{
				"content": [
					"Set the Type and minimum level to filter the desired system logs. The Level list is in descending order, with the lowest level listed last.",
					"Click Save Log to save the system logs file to the local computer."
				],
				"title": "To save system logs to the local computer",
				"type": "step"
			}
		],
		"TITLE": "System Log"
	},
	"logCenter": {
		"CONTENT": [
			{
				"content": "Basic Log is collected by default. You can view the general log of your device during operation in the table.",
				"type": "paragraph"
			},
			{
				"content": "Advanced Log",
				"type": "title"
			},
			{
				"content": "If you encounter a problem with your device that needs to be fixed, you can enable the Advanced Log collection feature to collect more detailed logs to help solve the problem.",
				"type": "paragraph"
			},
			{
				"content": [
					"Turn on the Enable switch. Since some logs may contain personal information (such as device name, MAC, IP, etc., but do not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can close it later here, and the permission will be revoked).",
					"Set the Collect Time Schedule. You need to set the collection time manually. After setting, you can see the start and end time of collection in the following section. When the end time is reached, the device will automatically stop the Advanced Log collection.",
					"Click Start to begin Log collection. You can stop the Log collection at any time after you have started it, you can also choose restart to restart the collection (the collected logs will be cleared) or click Update Now to update the Log collection status.",
					"Click Download to download the collected logs. When a collected log exists, you can download the log through the Download button."
				],
				"title": "To use Advanced Log",
				"type": "step"
			},
			{
				"content": "Collection Type configuration",
				"type": "title2"
			},
			{
				"content": "You can define the collection policy for each type of log in the Log Collection Type, and if you are not sure if you need to adjust it or how to configure it, keep the default configuration.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "1. Stored on the Local Device by default, if there are too many logs, the old logs will be overwritten.",
						"type": "paragraph"
					},
					{
						"content": "2. If you choose External Storage, log stores the backup to an external device or server, and you can keep all logs.",
						"type": "paragraph"
					}
				],
				"content": "The system will collect System Log by default. You can configure the log collection level and log storage location here.",
				"title": "System Log",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "1. Stored on the Local Device by default, if there are too many logs, the old logs will be overwritten.",
						"type": "paragraph"
					},
					{
						"content": "2. If you choose External Storage, log stores the backup to an external device or server, and you can keep all logs.",
						"type": "paragraph"
					}
				],
				"content": "When enabled, the system will periodically collect runtime information. You can manually specify the collection period.",
				"title": "Runtime Log",
				"type": "name"
			},
			{
				"content": "Remote Server Configuration",
				"type": "title2"
			},
			{
				"content": "You can optionally configure a remote file server to save logs.",
				"type": "paragraph"
			},
			{
				"content": "Upload",
				"type": "title2"
			},
			{
				"content": "Configure the server information used to upload the Log file. The Log will be uploaded as a file to the file server you specify after each generation.",
				"type": "paragraph"
			},
			{
				"content": [
					"Set the URL of the Remote Server.",
					"Set a file path on the Remote Server to save logs.",
					" Set up TLS for secure transfers."
				],
				"title": "",
				"type": "step"
			},
			{
				"content": "Logging",
				"type": "title2"
			},
			{
				"content": "Configure the server information used to transfer System Log. The server side should support RFC5424 protocol. When enabled, System Log will be streamed to the server continuously.",
				"type": "paragraph"
			},
			{
				"content": [
					"Choose a log level to upload all logs at that severity level and above.",
					"Enter the IP address and port for the remote log server.",
					"Set a timeout period after which log uploads will automatically stop."
				],
				"title": "",
				"type": "step"
			}
		],
		"TITLE": "Basic Log"
	},
	"logConf": {
		"CONTENT": [
			{
				"content": "This feature allows you to cache the system logs to the router's local memory or send the system logs to a remote server.",
				"display": "!('INCLUDE_WE_REMOVE_LOG_CONTROL' in window && INCLUDE_WE_REMOVE_LOG_CONTROL)",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Save Locally.",
					"Select the minimum level of system logs to be saved from the drop-down list. The list is in descending order, with the lowest level listed last.",
					"Click Save."
				],
				"display": "!('INCLUDE_WE_REMOVE_LOG_CONTROL' in window && INCLUDE_WE_REMOVE_LOG_CONTROL)",
				"title": "To cache the system logs to the router's local memory",
				"type": "step"
			},
			{
				"content": [
					"Select Save Remotely. If the remote server has a log viewer client or a sniffer tool implemented, you can view and analyze the system log remotely in real-time.",
					"Select the minimum level of system logs to be saved from the drop-down list. The list is in descending order, with the lowest level listed last.",
					"Specify the IP address of the remote system log server in the Server IP field.",
					"Specify the port number of the remote system log server in the Server Port field.",
					"Select the local facility name of the remote server from the drop-down list.",
					"Click Save."
				],
				"title": "To send the system log to a remote server",
				"type": "step"
			}
		],
		"TITLE": "Log Settings"
	},
	"lteSmsDraftbox": {
		"CONTENT": [
			{
				"content": "This box displays all unsent messages. You can click the <b>Edit</b> button to edit the message and send it out.<br><br>Click <b>Refresh</b> to refresh the draft box.<br>Click <b>Delete</b> to delete the message(s) you select.",
				"type": "paragraph"
			}
		],
		"TITLE": "Drafts"
	},
	"lteSmsInbox": {
		"CONTENT": [
			{
				"content": "This box displays the messages you have received.<br><br>Click <b>Refresh</b> to refresh the inbox.<br>Click <b>Delete</b> to delete the message(s) you select.",
				"type": "paragraph"
			}
		],
		"TITLE": "Inbox"
	},
	"lteSmsNewMsg": {
		"CONTENT": [
			{
				"content": "Enter the receiver's phone number in the <b>Phone Number</b> field and enter your message in the <b>Content</b> field. Click <b>Send</b> to send out your message.",
				"type": "paragraph"
			}
		],
		"TITLE": "New Message"
	},
	"lteSmsOutbox": {
		"CONTENT": [
			{
				"content": "This box displays the messages you have successfully sent.<br><br>Click <b>Refresh</b> to refresh the outbox.<br>Click <b>Delete</b> to delete the message(s) you select.",
				"type": "paragraph"
			}
		],
		"TITLE": "Outbox"
	},
	"lteSmsSettings": {
		"CONTENT": [
			{
				"content": "SMS Settings allows you to configure the <b>Message Center</b>. When <b>Message Center</b> is enabled, you can change the <b>Message Center Number</b>, which is the phone number that messages will be sent via. It is recommended not to change it because a wrong message center number will affect the SMS function of the router.",
				"type": "paragraph"
			}
		],
		"TITLE": "SMS Settings"
	},
	"lteUssd": {
		"CONTENT": [
			{
				"content": "Unstructured Supplementary Service Data (USSD) is a technology that allows you to communicate with your service provider using short codes. It usually consists of a number that starts with * and ends with #. You can query various services on this page.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enter the USSD request supported by the carrier and click <b>Send</b>.",
					"You will see the message returned from the carrier in the <b>USSD Result</b> box."
				],
				"title": "To query service data",
				"type": "step"
			}
		],
		"TITLE": "USSD"
	},
	"macFilter": {
		"CONTENT": [
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Toggle On to control WiFi access using the MAC address of individual devices.':'Toggle On to control wireless access using the MAC address of individual devices.') + "",
				"section": "s_mac_filter_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'Restrict WiFi access (WiFi MAC Filtering)':'Wireless MAC Filtering') + "",
				"type": "name"
			},
			{
				"content": "Filtering Rules",
				"section": "s_filtering_rules",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select to block WiFi access from the devices in the list below.':'Select to block wireless access from the devices in the list below.') + "",
				"section": "s_filtering_rules",
				"title": "Block wireless access from the devices in the list below.",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select to allow WiFi access only from the devices in the list below.':'Select to allow wireless access only from the devices in the list below.') + "",
				"section": "s_filtering_rules",
				"title": "" + (window['INCLUDE_WISP_DE']?'Allow WiFi access only from the devices in the list below.':'Allow wireless access only from the devices in the list below.') + "",
				"type": "name"
			},
			{
				"content": "Devices List",
				"section": "s_devices_list",
				"type": "title"
			},
			{
				"content": "Displays the MAC address and description of the device.",
				"section": "s_devices_list",
				"title": "MAC Address/Description",
				"type": "name"
			},
			{
				"content": "Click the Bulb icon to enable or disable the MAC filtering of the device.",
				"section": "s_devices_list",
				"title": "Enable",
				"type": "name"
			},
			{
				"content": "Displays options to Modify or Delete the corresponding entry.",
				"section": "s_devices_list",
				"title": "Modify",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Enter the MAC address of the device.",
					"Enter a description of the device.",
					"Click Enable this entry.",
					"Click OK."
				],
				"section": "s_devices_list",
				"title": "To add a new device",
				"type": "step"
			},
			{
				"content": "Devices Online",
				"section": "s_devices_online",
				"type": "title"
			},
			{
				"content": "Displays the name of the connected device.",
				"section": "s_devices_online",
				"title": "Device Name",
				"type": "name"
			},
			{
				"content": "Displays the IP address of the connected device.",
				"section": "s_devices_online",
				"title": "IP Address",
				"type": "name"
			},
			{
				"content": "Displays the MAC address of the connected device.",
				"section": "s_devices_online",
				"title": "MAC Address",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Displays the connection type of the connected device, either wired or WiFi wireless.':'Displays the connection type of the connected device, either wired or wireless.') + "",
				"section": "s_devices_online",
				"title": "Connection Type",
				"type": "name"
			},
			{
				"content": "<strong>To block one or multiple devices</strong><br>In the Devices Online table, select the devices that you wish to block, click Block above the table. The selected devices will be automatically added to the Devices in Deny List.",
				"section": "s_devices_online",
				"type": "paragraph"
			}
		],
		"TITLE": "MAC Filter Settings"
	},
	"manageCtrl": {
		"CONTENT": [
			{
				"content": "Administration allows you to manage the login password and the access permission of the connected clients to the router.",
				"type": "paragraph"
			},
			{
				"content": "Account Management",
				"display": "clientLocal === 1",
				"section": "s_account_management",
				"type": "title"
			},
			{
				"content": "This feature allows you to change your login password.",
				"display": "clientLocal === 1",
				"section": "s_account_management",
				"type": "paragraph"
			},
			{
				"content": [
					"Enter Old Password.",
					"Enter New Password.",
					"Confirm New Password.",
					"Click Save."
				],
				"display": "clientLocal === 1",
				"section": "s_account_management",
				"title": "To change the password",
				"type": "step"
			},
			{
				"content": "Session Timeout",
				"display": "window['INCLUDE_WEB_SESSION_CONFIG']",
				"type": "title"
			},
			{
				"content": "This feature allows you to manage the session timeout for web.",
				"display": "window['INCLUDE_WEB_SESSION_CONFIG']",
				"type": "paragraph"
			},
			{
				"content": "User Account Permission Settings",
				"display": "$.userType == 'Admin'",
				"section": "s_user_permission_settings",
				"type": "title"
			},
			{
				"content": "Decide which settings are visible/editable/remotely accessible on the router’s web page for your customers.",
				"display": "$.userType == 'Admin'",
				"section": "s_user_permission_settings",
				"type": "paragraph"
			},
			{
				"content": "" + ($.getBrandConfig('agile')) + " Config",
				"display": "($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG)",
				"section": "s_aginet_config",
				"type": "title"
			},
			{
				"content": "Save current settings as default settings.",
				"display": "($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG)",
				"section": "s_aginet_config",
				"type": "paragraph"
			},
			{
				"content": "Decide whether to disable the superadmin account after saving " + ($.getBrandConfig('agile')) + " Config settings.",
				"display": "($.userType == 'Admin' && INCLUDE_USER_RESTRICTION && INCLUDE_WEB_AGILECONFIG)",
				"section": "s_superadmin_config",
				"type": "paragraph"
			},
			{
				"content": "Decide whether to disable restore all default settings to Vendor default value through telnet.",
				"display": "($.userType == 'Admin' && INCLUDE_AGC_DIS_TELNETFULLRESET && INCLUDE_WEB_AGILECONFIG)",
				"section": "s_telnet_fullreset",
				"type": "paragraph"
			},
			{
				"content": "Enable Save Easymesh Topology Information, the device’s role and mesh information will be saved as the default settings. After being reset, the device will retain its role as a controller and agents will automatically reconnect to the device.",
				"display": "($.userType == 'Admin' && INCLUDE_WEB_AGILECONFIG && INCLUDE_EASYMESH_RESET_SAVE_MESH_ROLE)",
				"section": "s_headDisableResetSaveMesh",
				"type": "paragraph"
			},
			{
				"content": "Local Management",
				"section": "s_local_management",
				"type": "title"
			},
			{
				"content": "This feature allows local devices to access and manage the router. By default, all local devices can access and manage the router via HTTP.",
				"section": "s_local_management",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.",
					"Keep the Port for HTTP and Port for HTTPS as the default settings.",
					"If you only want to allow one specific device to manage the router, enter the IP Address or MAC Address of the device in the IP/MAC Address field.",
					"Click Save.",
					"Now you can manage the router via HTTP (http://" + ($.getdomain()) + ") or/and HTTPS (https://" + ($.getdomain()) + ")."
				],
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"section": "s_local_management",
				"title": "To change the local management settings",
				"type": "step"
			},
			{
				"content": [
					"Enable Local Management via HTTPS if you want to access the router via both HTTPS and HTTP, or keep it disabled if you only want to access the router via HTTP.",
					"Keep the Port for HTTP and Port for HTTPS as the default settings.",
					"If you only want to allow one specific device to manage the router, enter the IP Address or MAC Address of the device in the IP/MAC Address field.",
					"Click Save.",
					"Now you can manage the router via HTTP (http://" + ($.getdomain()) + ") or/and HTTPS (https://" + ($.getdomain()) + ")."
				],
				"display": "!(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"section": "s_local_management",
				"title": "To change the local management settings",
				"type": "step"
			},
			{
				"content": "Note If a warning pops up when you visit https//" + ($.getdomain()) + ", click Trust (or a similar option) to continue.",
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"section": "s_local_management",
				"type": "paragraph"
			},
			{
				"content": "Note If a warning pops up when you visit https//" + ($.getdomain()) + ", click Trust (or a similar option) to continue.",
				"display": "!(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"section": "s_local_management",
				"type": "paragraph"
			},
			{
				"content": "Remote Management",
				"display": "$.routerMode != 'AP'",
				"section": "s_remote_management",
				"type": "title"
			},
			{
				"content": "The Remote Management feature allows remote devices to access and manage the router. By default, all remote devices cannot access and manage the router.",
				"display": "$.routerMode != 'AP'",
				"section": "s_remote_management",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Remote Management if you want to allow Remote Management via HTTPS, or enable Remote Management and then disable Remote Management via HTTPS if you want to allow Remote Management via HTTP.",
					"Keep the Port as the default setting.",
					{
						"children": [
							{
								"content": "Enter the IP Address of the remote device to access the router.",
								"display": "$.routerMode != 'AP'",
								"section": "s_remote_management",
								"title": "Only the Following IP Addresses",
								"type": "name"
							},
							{
								"content": "All remote devices can access the router.",
								"display": "$.routerMode != 'AP'",
								"section": "s_remote_management",
								"title": "All",
								"type": "name"
							}
						],
						"content": "Select to decide which remote device can access the router remotely",
						"display": "$.routerMode != 'AP'",
						"section": "s_remote_management",
						"type": "paragraph"
					},
					"Click Save.",
					"Now you can remotely manage the router via the address displayed under Manage This Router via the Address."
				],
				"display": "$.routerMode != 'AP'",
				"section": "s_remote_management",
				"title": "To set up Remote Management",
				"type": "step"
			},
			{
				"content": "Note If a warning pops up when you visit the above address remotely, click Trust (or a similar option) to continue.",
				"display": "$.routerMode != 'AP'",
				"section": "s_remote_management",
				"type": "paragraph"
			},
			{
				"content": "Http Referer Head Check",
				"section": "s_referer_head_check",
				"type": "title"
			},
			{
				"content": "This feature protects network against CSRF attacks. Select this option to enable or disable the HTTP Referer Header Check.",
				"section": "s_referer_head_check",
				"type": "paragraph"
			},
			{
				"content": "Certificate",
				"section": "s_certificate",
				"type": "title"
			},
			{
				"content": "A file that provides you with authentication information. Download and install the certificate for Local/Remote Management via HTTPS if you need it. Once the certificate is installed, warnings will not pop up when you access the router via HTTPS.",
				"section": "s_certificate",
				"type": "paragraph"
			},
			{
				"content": "Note For the comprehensive guide, please refer to the User Guide on the product's support page.",
				"section": "s_certificate",
				"type": "paragraph"
			},
			{
				"content": "ICMP Ping",
				"section": "s_icmp_ping",
				"type": "title"
			},
			{
				"content": "ICMP (Internet Control Message Protocol) Ping is used to diagnose the network by sending ICMP echo request packets to the target remote or local host and waiting for an ICMP response.",
				"section": "s_icmp_ping",
				"type": "paragraph"
			},
			{
				"content": "Select if you want the computers on a public network to ping the router's WAN IP address.",
				"display": "$.routerMode != 'AP'",
				"section": "s_icmp_ping",
				"title": "Remote",
				"type": "name"
			},
			{
				"content": "Select if you want the computers on a private network to ping the router's LAN IP address.",
				"section": "s_icmp_ping",
				"title": "Local",
				"type": "name"
			},
			{
				"content": "Session ID",
				"display": "INCLUDE_PADT_PRECEDE",
				"section": "s_session_id",
				"type": "title"
			},
			{
				"content": "When Session ID function is enabled, it will be saved into Flash every time the PPP connection is updated. This can prevent some problems of PPPoE/L2TP/PPTP connection being rejected to reconnect to servers when the device is powered off or the network disconnect accidentally.",
				"display": "INCLUDE_PADT_PRECEDE",
				"section": "s_session_id",
				"type": "paragraph"
			}
		],
		"TITLE": "Administration"
	},
	"more": {
		"CONTENT": [
			{
				"content": "Download the " + ($.getAppConfig('name')) + " app and subscribe to enjoy the full features of HomeShield.",
				"type": "paragraph"
			}
		],
		"TITLE": "More Features"
	},
	"multiSSID": {
		"CONTENT": [
			{
				"content": "Click the corresponding button to enable the 2.4GHz or 5GHz Multi-SSID Network.",
				"display": "INCLUDE_WIFI_6G != 1",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "Click the corresponding button to enable the 2.4GHz, 5GHz or 6GHz Multi-SSID Network.",
				"display": "INCLUDE_WIFI_6G == 1",
				"title": "2.4GHz | 5GHz | 6GHz",
				"type": "name"
			},
			{
				"content": "Click the corresponding button to enable the Multi-SSID.",
				"title": "Enable",
				"type": "name"
			},
			{
				"content": "Either use the default SSID or create a new name using 1 to 32 characters. This field is case-sensitive.",
				"title": "Network Name (SSID)",
				"type": "name"
			},
			{
				"content": "Select this checkbox if you want to hide the Multi-SSID.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "" + (window['INCLUDE_WISP_DE']?'Select this option to disable the WiFi Encryption. This is not recommended.':'Select this option to disable the wireless security. This is not recommended.') + "",
						"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Security off':'No Security') + "",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "" + (window['INCLUDE_WISP_DE']?'Select a security version. WPA3-SAE is more secure. However, please make sure your WiFi device support WPA3-SAE before enabling it. If you are not sure, please select Auto.':'Select a security version. WPA3-SAE is more secure, but make sure your wireless clients support this. If you are not sure, select Auto.') + "",
								"title": "Version",
								"type": "name"
							},
							{
								"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
								"title": "Encryption",
								"type": "name"
							},
							{
								"content": "Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
								"title": "Password",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
										"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
										"title": "1",
										"type": "name"
									},
									{
										"content": "The password should not have consecutive identical characters and should not be the same as Network Name (SSID).",
										"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
										"title": "2",
										"type": "name"
									}
								],
								"content": "Enter a password that meets the following requirements:",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"title": "Password",
								"type": "name"
							}
						],
						"content": "Select this option to enable the wireless security. This is highly recommended to protect the Multi-SSID Network from unauthorized access. If selected, configure the following.",
						"title": "WPA/WPA2/WPA3-Personal",
						"type": "name"
					}
				],
				"content": "Select one of the following security options",
				"title": "Security",
				"type": "name"
			},
			{
				"content": "Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with each other via methods such as Network Neighborhood and Ping.",
				"title": "Allow guests to see each other",
				"type": "name"
			},
			{
				"content": "Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with the devices connected to your router’s LAN ports or main network via methods such as Network Neighborhood and Ping.",
				"display": "INCLUDE_EASYMESH_TS == 0",
				"title": "Allow guests to access my local network",
				"type": "name"
			},
			{
				"content": "If your ISP provides a specific (fixed) DNS IP address for Multi-SSID, enable \"Use the Following DNS Addresses\" and enter the address(es) in the DNS Server field. Otherwise, disable this feature to obtain the DNS IP address(es) assigned by the server automatically.",
				"display": "INCLUDE_WIFI_MSSID_DNS_SETTING == 1",
				"title": "Use the Following DNS Addresses",
				"type": "name"
			},
			{
				"content": "With Multi SSID Schedule, you can disable the Multi SSID wireless signal during a specific period. For example, you can turn off the Multi SSID wireless signal between 00:00 am and 07:00 am.<br><br> <strong>Note</strong><br> This function will enable the Multi SSID first.",
				"display": "INCLUDE_WIFI_MSSID_SCHEDULE == 1",
				"title": "Wireless Schedule",
				"type": "name"
			}
		],
		"TITLE": "Multi-SSID"
	},
	"multiSSIDBasic": {
		"CONTENT": [
			{
				"content": "Click the corresponding button to enable the 2.4GHz or 5GHz Multi-SSID Network.",
				"display": "INCLUDE_WIFI_6G != 1",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "Click the corresponding button to enable the 2.4GHz, 5GHz or 6GHz Multi-SSID Network.",
				"display": "INCLUDE_WIFI_6G == 1",
				"title": "2.4GHz | 5GHz | 6GHz",
				"type": "name"
			},
			{
				"content": "Click the corresponding button to enable the Multi-SSID.",
				"title": "Enable",
				"type": "name"
			},
			{
				"content": "Either use the default SSID or create a new name using 1 to 32 characters. This field is case-sensitive.",
				"title": "Network Name (SSID)",
				"type": "name"
			},
			{
				"content": "Select this checkbox if you want to hide the Multi-SSID.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"content": "Tick this checkbox if you want to allow the clients in your Multi-SSID network to communicate with the devices connected to your router’s LAN ports or main network via methods such as Network Neighborhood and Ping.",
				"display": "INCLUDE_EASYMESH_TS == 0",
				"title": "Allow guests to access my local network",
				"type": "name"
			}
		],
		"TITLE": "Multi-SSID"
	},
	"multipleNat": {
		"CONTENT": [
			{
				"content": "Multi-NAT can be used where you have been allocated multiple public IP addresses by your ISP. Instead of a many-to-one relationship, you can have a one-to-one relationship between a public IP address and an internal/private IP address.",
				"display": "INCLUDE_MULTIPLE_NAT",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "Configure a specific WAN IP. All the LAN packets will pass through the WAN by this IP setting.",
						"display": "INCLUDE_MULTIPLE_NAT",
						"title": "Server",
						"type": "name"
					},
					{
						"content": "Configure a specific LAN IP to correspond to a specific WAN IP. Packets of the specific LAN IP will pass through the WAN by this specific WAN IP setting.",
						"display": "INCLUDE_MULTIPLE_NAT",
						"title": "One-One",
						"type": "name"
					},
					{
						"content": "Configure a segment of LAN IPs to correspond to a specific WAN IP. Packets of this segment of LAN IPs will pass through the WAN by this specific WAN IP setting.",
						"display": "INCLUDE_MULTIPLE_NAT",
						"title": "Many-One",
						"type": "name"
					},
					{
						"content": "Configure the specific segment of LAN IPs to correspond to the specific segment of WAN IPs. Packets of  this segment of LAN IPs will pass through the WAN by this specific WAN IP setting. The specified WAN IPs can be less than LAN IPs. The Many-Many profile will work as several Many-One profiles each of which binds several LAN IPs with one WAN IP.",
						"display": "INCLUDE_MULTIPLE_NAT",
						"title": "Many-Many",
						"type": "name"
					}
				],
				"display": "INCLUDE_MULTIPLE_NAT",
				"title": "NAT Mode",
				"type": "name"
			},
			{
				"content": [
					"Click <b>Add</b> to create a profile for a NAT.",
					"Choose a NAT mode: Server/One-One/Many-One/Many-Many.",
					"Set the basic information for the profile.（Refer to <b>NAT Mode</b> for details.）",
					"Click <b>Enable</b> and click the <b>Save</b> button to save the profile."
				],
				"display": "INCLUDE_MULTIPLE_NAT",
				"title": "To create a NAT",
				"type": "step"
			}
		],
		"TITLE": "Multiple NAT"
	},
	"networkCheck": {
		"CONTENT": [
			{
				"content": "Network Security",
				"type": "title2"
			},
			{
				"content": "To enhance the Wi-Fi security, set a password using a mix of digits, letters and symbols.",
				"title": "Wi-Fi Password",
				"type": "name"
			},
			{
				"content": "Guest network provides your guests with a separate network without disclosing your main network, thus protecting your home network security. However, it is recommended to use a strong password or disable Guest Network when not needed to avoid being hacked.",
				"title": "Guest Network",
				"type": "name"
			},
			{
				"content": "A new firmware is released to improve user experience by fixing bugs, enhancing stability or adding new features. It is recommended to update the firmware to the latest version.",
				"title": "Firmware Update",
				"type": "name"
			},
			{
				"content": "Remote Management allows you to access the web management page of the router from the internet, which may bring security risks. It is recommended to disable this feature when not needed. To disable it, go to the Administration page of the web management page of the router.",
				"title": "Remote Management",
				"type": "name"
			},
			{
				"content": "It is recommended to disable this feature to ignore ping packets from the WAN, thus protecting your network from potential attacks.",
				"title": "Respond to Pings from WAN",
				"type": "name"
			},
			{
				"content": "DMZ, Port Triggering, and Virtual Servers allow access to the local devices and servers from the internet, which may bring security risks. It is recommended to disable these features when not needed. To disable these features, go to the NAT Forwarding page of the web management page of the router.",
				"title": "DMZ, Port Triggering, Virtual Servers",
				"type": "name"
			}
		],
		"TITLE": "Network Check"
	},
	"networkMap": {
		"CONTENT": [
			{
				"content": "In Network Map, you can view the current network connection status and wireless information of the router and the information of connected devices.",
				"type": "paragraph"
			},
			{
				"content": "Internet",
				"type": "title"
			},
			{
				"content": "Displays the Internet information.",
				"type": "paragraph"
			},
			{
				"content": "Speed Test",
				"display": "INCLUDE_SPEEDTEST && !$.hideSpeedtest",
				"type": "title"
			},
			{
				"content": "This feature tests the current upload and download speeds you're getting from your service provider and provides helpful advice about your internet's capabilities.",
				"display": "INCLUDE_SPEEDTEST && !$.hideSpeedtest",
				"type": "paragraph"
			},
			{
				"content": "Tip For a more accurate result, try closing down other apps and programs.",
				"display": "INCLUDE_SPEEDTEST && !$.hideSpeedtest",
				"type": "paragraph"
			},
			{
				"content": "History - A record of previous speed tests.",
				"display": "INCLUDE_SPEEDTEST && !$.hideSpeedtest",
				"type": "paragraph"
			},
			{
				"content": "Test Again - Click to perform a speed test.",
				"display": "INCLUDE_SPEEDTEST && !$.hideSpeedtest",
				"type": "paragraph"
			},
			{
				"content": "Main AP",
				"type": "title"
			},
			{
				"content": "Displays the current network information of the wireless networks and the LAN ports.",
				"type": "paragraph"
			},
			{
				"content": "Mesh Devices",
				"display": "INCLUDE_ONEMESH",
				"type": "title"
			},
			{
				"content": "Displays the name of the mesh device connected to the router.",
				"display": "INCLUDE_ONEMESH",
				"title": "Name",
				"type": "name"
			},
			{
				"content": "Displays the product model of the mesh device.",
				"display": "INCLUDE_ONEMESH",
				"title": "Model",
				"type": "name"
			},
			{
				"content": "Displays the connection status of the mesh device.",
				"display": "INCLUDE_ONEMESH",
				"title": "Status",
				"type": "name"
			},
			{
				"content": "Displays the location of the mesh device.",
				"display": "INCLUDE_ONEMESH",
				"title": "Location",
				"type": "name"
			},
			{
				"content": "You can click <span class=\"table-grid-icon edit-modify-icon\"></span> to modify the device information.",
				"display": "INCLUDE_ONEMESH",
				"type": "paragraph"
			},
			{
				"content": "MLO",
				"display": "INCLUDE_WIFI_MLO && INCLUDE_WISP_DE",
				"type": "title"
			},
			{
				"content": "With MLO, WiFi 7 supports establishing multiple links between the Station (STA, such as your phone) and WiFi access point (AP, such as your router). For clients supporting MLO, enable MLO can increase throughput, reduce latency, and improve reliability.",
				"display": "INCLUDE_WIFI_MLO && INCLUDE_WISP_DE",
				"type": "paragraph"
			},
			{
				"content": "Mesh Devices",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "title"
			},
			{
				"content": "Displays the mesh devices connected to the router.",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "paragraph"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Clients':'Wired/Wireless Clients') + "",
				"type": "title"
			},
			{
				"content": "Displays the network name (editable), assigned IP address and MAC address of the connected clients of the router.",
				"type": "paragraph"
			},
			{
				"content": "Phone",
				"display": "INCLUDE_VOIP",
				"type": "title"
			},
			{
				"content": "Displays the device name and phone numbers that are in use.",
				"type": "paragraph"
			},
			{
				"content": "Displays the numbers used by your telephony devices to receive incoming calls through your router.",
				"display": "INCLUDE_VOIP",
				"title": "Number for Incoming Calls",
				"type": "name"
			},
			{
				"content": "Displays phone numbers that are used to make calls between telephony devices connected to the same router. It is preset and could not be changed.",
				"display": "INCLUDE_VOIP",
				"title": "Internal Number",
				"type": "name"
			},
			{
				"content": "Displays the numbers used by your telephony devices to make outgoing calls through your router. The default is Auto, which means the router will select an available number to be the outgoing number which can be changed on the VoIP page.",
				"display": "INCLUDE_VOIP",
				"title": "Number for Outgoing Calls",
				"type": "name"
			},
			{
				"content": "Call Log",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "title"
			},
			{
				"content": "Call Log records the details of incoming calls and outgoing calls through your router. Toggle On to enable Call Log.",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "paragraph"
			},
			{
				"content": "Voice Mail List",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "title"
			},
			{
				"content": "This table displays details of all recorded voice mails.",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "paragraph"
			},
			{
				"content": "USB Disk",
				"display": "INCLUDE_USB_STORAGE",
				"type": "title"
			},
			{
				"content": "Displays relevant information of USB disk connected to the router via USB port.",
				"display": "INCLUDE_USB",
				"type": "paragraph"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'USB Printer':'Printer') + "",
				"display": "INCLUDE_USB_OVER_IP",
				"type": "title"
			},
			{
				"content": "Displays the name of the printer connected to the router via USB port.",
				"display": "INCLUDE_USB",
				"type": "paragraph"
			}
		],
		"TITLE": "Network Map"
	},
	"openvpnServer": {
		"CONTENT": [
			{
				"content": "With OpenVPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.",
				"section": "s_openvpn",
				"type": "paragraph"
			},
			{
				"content": "Select the communication protocol for the OpenVPN server UDP or TCP.",
				"section": "s_openvpn",
				"title": "Service Type",
				"type": "name"
			},
			{
				"content": "Enter a communication port number between 1024 and 65535. The default and common service port is 1194.",
				"section": "s_openvpn",
				"title": "Service Port",
				"type": "name"
			},
			{
				"content": "Enter the range of IP addresses that can be leased to the clients by the OpenVPN server.",
				"section": "s_openvpn",
				"title": "VPN Subnet/Netmask",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Client can only access the home network. The client's default route will not be changed.",
						"section": "s_openvpn",
						"title": "Home Network Only",
						"type": "name"
					},
					{
						"content": "Client can access the home network, and Internet sites or services with a geographic limitation when you are out of the country. The client's default route will be altered.",
						"section": "s_openvpn",
						"title": "Internet and Home Network",
						"type": "name"
					}
				],
				"content": "Select the access type for the OpenVPN client.",
				"section": "s_openvpn",
				"title": "Client Access",
				"type": "name"
			},
			{
				"content": "Certificate",
				"section": "s_certificate",
				"type": "title"
			},
			{
				"content": "Use the certificate for the information and identity of VPN connection for remote clients.<br />Click Generate to generate a new certificate.",
				"section": "s_certificate",
				"type": "paragraph"
			},
			{
				"content": "Configuration File",
				"section": "s_configuration_file",
				"type": "title"
			},
			{
				"content": "Remote clients will use the configuration file to access the router.<br />Click Export to save the OpenVPN configuration file.",
				"section": "s_configuration_file",
				"type": "paragraph"
			},
			{
				"content": "VPN Client Installation Guide",
				"type": "title"
			},
			{
				"content": "Before you configure the OpenVPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for WAN port. And make sure the external port of NAT settings is not the service port, and the System Time is synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Enable VPN Server.",
					"Configure the OpenVPN server parameters (Service Type, Service Port, Client Access and VPN Subnet/Netmask) and click Save.",
					"Click Export to save the configuration file.",
					"On the client devices, download and install the OpenVPN client utility from the website openvpn.net.The official supported platforms include Windows, Mac OSX, and Linux.",
					"Launch the OpenVPN client utility and add a new VPN connection using the saved configuration file to connect the client device to the VPN server."
				],
				"title": "To connect the client devices to the OpenVPN server",
				"type": "step"
			},
			{
				"content": "Note To learn more about OpenVPN clients, visit the website openvpn.net.",
				"type": "paragraph"
			}
		],
		"TITLE": "OpenVPN"
	},
	"operateMode": {
		"CONTENT": [
			{
				"content": "In this mode, your router connects to the Internet directly via Dynamic IP, Static IP, PPPoE, L2TP or PPTP and shares the Internet access to multiple wired or wireless devices. NAT, firewall and DHCP server are enabled by default. Select this mode if you are a first-time user or you are not currently using any other routers.",
				"title": "Router",
				"type": "name"
			},
			{
				"content": "In this mode, your router connects to a wired or wireless router via an Ethernet cable and extends the wireless coverage of your existing network. Functions like NAT, Parental Controls and QoS are not supported in this mode. The IP address of this router is assigned by the root router's DHCP Server. If you don't know the IP address of this router, you can use http//" + ($.getdomain()) + " to log in to the web management page.",
				"title": "Access Point",
				"type": "name"
			},
			{
				"content": "In this mode, your router connects to a  wireless router  and extends the wireless coverage of your existing network. Functions like NAT, Parental Controls and QoS are not supported in this mode. The IP address of this router is assigned by the root router's DHCP Server. If you don't know the IP address of this router, you can use http//" + ($.getdomain()) + " to log in to the web management page.",
				"display": "INCLUDE_RE_MODE && !(INCLUDE_EASYMESH && $.easymeshEnable == '1')",
				"title": "Range Extender",
				"type": "name"
			}
		],
		"TITLE": "Operation Mode"
	},
	"packetCapture": {
		"CONTENT": [
			{
				"content": "This feature can capture the packets of the WAN interface and save the captured packets on the device or upload to the remote server.",
				"section": "s_packet_capture_settings",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Packet Capture Since some data packets may contain personal information (such as MAC, IP, etc., but will not contain real-time network content), you need to agree to the data collection agreement in the pop-up window (when the collection is no longer needed, you can later close it here, and the permission will be revoked).",
					"Set password of your root account.If you're using default login password, please change it.",
					"Set a Timeout duration after which Packet Capture will disable automatically.",
					"Set the maximum file size of captured packets according to Maximum memory usage.",
					"Select a WAN port to capture network packets.",
					"Set the direction of network packets.",
					"Set the filename of the capture file.",
					"Select the storage path of the capture file.",
					"Start capture."
				],
				"section": "s_packet_capture_settings",
				"title": "To use Packet Capture",
				"type": "step"
			},
			{
				"content": "Packet Capture History",
				"section": "s_packet_capture_history",
				"type": "title"
			},
			{
				"content": "This table displays the history of capture and you can delete/upload/download the capture file.",
				"section": "s_packet_capture_history",
				"type": "paragraph"
			},
			{
				"content": "Remote File Server",
				"section": "s_packet_capture_upload",
				"type": "title"
			},
			{
				"content": "Settings of remote server, if you need to upload the capture file, please set your remote server URL,transaction protocol,username and password.",
				"section": "s_packet_capture_upload",
				"type": "paragraph"
			}
		],
		"TITLE": "Packet Capture"
	},
	"parentCtrl": {
		"CONTENT": [
			{
				"content": "With Parental Controls, you can block inappropriate, explicit and malicious websites; restrict access by certain times of day (for example, Facebook or YouTube during homework time).",
				"section": "s_parental_controls",
				"type": "paragraph"
			},
			{
				"content": "Devices Under Parental Controls",
				"section": "s_devices_under_parental_control",
				"type": "title"
			},
			{
				"content": "This table displays the information and settings of the devices that are currently restricted by Parental Controls.",
				"section": "s_devices_under_parental_control",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On Parental Controls.",
					"Click Add.",
					"Click Scan to choose a currently connected device from the Access Devices List; or enter the Device Name and MAC Address manually to add a device that is not connected.",
					"Click the Effective Time icon to specify a time period during which the restriction applies.",
					"Enter a brief description into the Description field.",
					"Select Enable This Entry.",
					"Click Save."
				],
				"section": "s_devices_under_parental_control",
				"title": "To restrict a new client device",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"section": "s_devices_under_parental_control",
				"type": "paragraph"
			},
			{
				"content": "Content Restriction",
				"section": "s_content_restriction",
				"type": "title"
			},
			{
				"content": "Content Restriction allows you to restrict access to specific websites using keywords and domain names. The client devices being controlled by Parental Controls can or cannot access these websites depending on the restriction policy you select.",
				"section": "s_content_restriction",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On Content Restriction.",
					"Select the Restriction Policy according to the needs:<br>A. If you want the controlled devices to have access to all websites except certain ones, select Deny List.<br>B. If you want the controlled devices to only have access to certain websites, select Allow List.",
					"Click Add a New Keyword to add a web address keyword (for example, wikipedia) or domain name to the Deny List or to the Allow List.",
					"Click Save."
				],
				"section": "s_content_restriction",
				"title": "To specify the content to access",
				"type": "step"
			}
		],
		"TITLE": "Parental Controls"
	},
	"parentCtrl_hs": {
		"CONTENT": [
			{
				"content": "Age",
				"type": "title"
			},
			{
				"content": "We will preset the parental controls rules based on the age range. You can always change it in profile settings.",
				"type": "paragraph"
			},
			{
				"content": "Categories",
				"type": "title"
			},
			{
				"content": "Select the categories of web content you want to block profiles from accessing.",
				"type": "paragraph"
			},
			{
				"content": [
					"Mature Content: Sites that contain violent, illicit, and adult content.",
					"Gaming: Sites that provide or give access to web-hosted or downloadable games, including online gaming, game console, and browser games.",
					"Streaming & Media: Sites that offer audio and/or video content, including music & audio, TV & video, home video/DVD, MP3/MIDI, and movies.",
					"Chat and Messaging: Sites that provide communication services, including email, chatting, and messaging.",
					"Online Shopping: Sites that offer online shopping services.",
					"Social: Sites that distribute personal expression or communication, linking people and their personal activities including social networking and dating/personals.",
					"File Sharing: Sites that provide or give access to file sharing and distribution, such as peer-to-peer sharing."
				],
				"title": "",
				"type": "step"
			}
		],
		"TITLE": "Parental Controls"
	},
	"parentCtrl_v2": {
		"CONTENT": [
			{
				"content": "Parental Controls allows you to set up unique restrictions on internet access for each member of your family. You can block inappropriate content, set daily limits for the total time spent online and restrict internet access to certain times of the day.",
				"section": "s_parental_controls",
				"type": "paragraph"
			},
			{
				"content": "To create a profile for internet access restrictions",
				"section": "s_parental_controls",
				"type": "title"
			},
			{
				"content": [
					"Click <b>Add</b> to create a profile for a family member.",
					{
						"content": [
							"Name the profile.",
							"Click <b>Add</b> and specify the devices belonging to the family member.",
							"Click <b>Next</b>."
						],
						"section": "s_parental_controls",
						"title": "Set the basic information for the profile.",
						"type": "step"
					},
					{
						"content": [
							"Select a filter level based on the age of the family member. Blocked content will then be displayed in the <b>Filter Content</b> list.",
							"(Optional) Delete items from the <b>Filter Content</b> list, add items from the <b>Available Categories</b> list, or click <b>Add a New Keyword</b> to add a filter keyword (for example, \"Facebook\") or URL.",
							"Click <b>Next</b>."
						],
						"section": "s_parental_controls",
						"title": "Specify the filter content for this profile.",
						"type": "step"
					},
					{
						"content": [
							"" + (window['INCLUDE_PCTL_OPTIMIZED']?'Click <b>Edit Time</b> to set the time that allows Internet accessed.':'Enable <b>Time Limits</b> for <b>Mon to Fri</b> and <b>Sat & Sun</b>, then set the daily internet time allowed.') + "",
							"" + (window['INCLUDE_PCTL_OPTIMIZED']?'Select your custom weekdays, enable <b>Time Limits</b> for <b>Weekdays and Weekends</b>.':'Enable <b>BedTime</b> on <b>School Nights</b> (Sunday to Thursday) and <b>Weekend</b> (Friday and Saturday), then set the time period during devices in the profile cannot access the internet.') + "",
							"Click <b>Save</b>."
						],
						"section": "s_parental_controls",
						"title": "Set time restrictions on internet access.",
						"type": "step"
					}
				],
				"section": "s_parental_controls",
				"title": "",
				"type": "step"
			},
			{
				"content": "To monitor internet usage of a family member",
				"section": "s_parental_controls",
				"type": "title"
			},
			{
				"content": [
					"Find the profile of the family member, then click the <b>Insights</b> icon.",
					"On the <b>Top 5 Visits</b> page, select a day of the last 7 days to check the time spent online and top visited websites. You can block the websites if needed.",
					"On the <b>Blocked History</b> page, select a day of the last 7 days to check the blocked website history. You can unblock websites if needed, and click <b>Unblocked Websites</b> to view them."
				],
				"section": "s_parental_controls",
				"title": "",
				"type": "step"
			},
			{
				"content": "To pause or resume internet access of a family member",
				"section": "s_parental_controls",
				"type": "title"
			},
			{
				"content": "Find the profile of the family member, then click the <b>Pause</b>/<b>Play</b> icon.",
				"section": "s_parental_controls",
				"type": "paragraph"
			}
		],
		"TITLE": "Parental Controls"
	},
	"plmnLock": {
		"CONTENT": [
			{
				"content": "You need to use a SIM card supported by your ISP for cellular surfing, if you need to remove this restriction, please contact your ISP to get an unlock code.",
				"type": "paragraph"
			}
		],
		"TITLE": "SIM Card Restriction"
	},
	"portFiltering": {
		"CONTENT": [
			{
				"content": "With Service Filtering, you can prevent certain users from accessing the specified service, even block Internet access completely.",
				"type": "paragraph"
			},
			{
				"content": "Filtering List",
				"type": "title"
			},
			{
				"content": "This table displays the details of all the filtering rules.",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On Service Filtering.",
					"Click Add.",
					"Select a service type from the drop-down list and the following four fields will be auto-populated. Select Custom when your desired service type is not listed, and enter the information manually.",
					"Specify the IP address(es) that this filtering rule will apply to.",
					"Click Save."
				],
				"title": "To add a filtering rule",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"type": "paragraph"
			}
		],
		"TITLE": "Service Filtering"
	},
	"portMirror": {
		"CONTENT": [
			{
				"content": "This feature copies network packets of the WAN port to a specific LAN port for data analysis and network monitoring.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Port Mirroring.",
					"Enter your password for current login account as key (this feature will only be enabled after verification).",
					"Select a LAN port to mirror network packets of the WAN port.",
					"Set a Timeout duration after which Port Mirroring will disable automatically. If you set Timeout to 0 seconds, Port Mirroring will not disable automatically.",
					"Save the settings."
				],
				"display": "INCLUDE_PORT_MIRROR_WITHOUT_AUTH != 1",
				"title": "To use Port Mirroring",
				"type": "step"
			},
			{
				"content": [
					"Enable Port Mirroring.",
					"Select a LAN port to mirror network packets of the WAN port.",
					"Set a Timeout duration after which Port Mirroring will disable automatically. If you set Timeout to 0 seconds, Port Mirroring will not disable automatically.",
					"Save the settings."
				],
				"display": "INCLUDE_PORT_MIRROR_WITHOUT_AUTH == 1",
				"title": "To use Port Mirroring",
				"type": "step"
			}
		],
		"TITLE": "Port Mirror"
	},
	"portTrigger": {
		"CONTENT": [
			{
				"content": "Port Triggering is used to forward traffic on a certain port to specific server on the network.",
				"type": "paragraph"
			},
			{
				"content": "The table displays the relevant parameters of the port triggering.",
				"type": "paragraph"
			},
			{
				"content": "Displays the name of the application.",
				"title": "Application",
				"type": "name"
			},
			{
				"content": "Displays the outgoing traffic port used to trigger a filtering rule of an outgoing connection.",
				"title": "Trigger Port",
				"type": "name"
			},
			{
				"content": "Displays the protocol used for Triggering Port. TCP, UDP, or All (All protocols supported by the router).",
				"title": "Triggering Protocol",
				"type": "name"
			},
			{
				"content": "Displays the port or port range used by the remote system. A response using one of these ports will be forwarded to the PC which triggers this rule. You can input at most 5 groups of ports (or port sections). Every group of ports must be separated with \",\" (commas), for example, 2000-2038, 2046, 2050-2051, 2085, 3010-3030.",
				"title": "External Port",
				"type": "name"
			},
			{
				"content": "Displays the protocol used for Incoming Port TCP, UDP, or ALL (all protocols supported by the router).",
				"title": "External Protocol",
				"type": "name"
			},
			{
				"content": "<strong>Note</strong><br>Each rule can only be used by one host at a time.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select an interface name from the drop-down list.",
					"Click View Existing Applications to select an application from the list to automatically populate the default values into the appropriate fields. If you want to add an unlisted application, manually enter the Application, Triggering Port, Triggering Protocol, External Port and External Protocol.",
					"Select Enable This Entry.",
					"Click Save."
				],
				"title": "To set up a Port Triggering rule",
				"type": "step"
			},
			{
				"content": "<strong>Note</strong><br>If you want to disable this rule, click the Bulb icon.",
				"type": "paragraph"
			}
		],
		"TITLE": "Port Triggering"
	},
	"pptpvpnServer": {
		"CONTENT": [
			{
				"content": "With PPTP VPN, you can use the Internet to easily and rapidly access the network when you are out of home. It may be prevented by some ISP. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"content": "Enter the range of IP addresses (up to 10 clients) that can be leased to the clients by the PPTP VPN server.",
				"title": "Client IP Address",
				"type": "name"
			},
			{
				"content": "Enter the username and password to authenticate clients to the PPTP VPN server.",
				"title": "Username and Password",
				"type": "name"
			},
			{
				"content": "VPN Client Installation Guide",
				"type": "title"
			},
			{
				"content": "Before you configure the PPTP VPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for the WAN port. Please make sure the external port of NAT settings is not 1723 and the System Time is synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Enable VPN Server.",
					"Configure the PPTP VPN server parameters and click Save.",
					"On the client devices, create a PPTP VPN connection. The official supported platforms include Windows, Mac OSX, Linux, iOS, and Android.",
					"Launch the PPTP VPN program, add a new connection and enter the domain name of the registered DDNS service or the static IP address that is assigned to the WAN port, to connect the client device to the PPTP VPN server."
				],
				"title": "To connect the client devices to the PPTP VPN server",
				"type": "step"
			}
		],
		"TITLE": "PPTP VPN"
	},
	"printSrv": {
		"CONTENT": [
			{
				"content": "Toggle On to enable the printer server function.",
				"title": "Printer Server",
				"type": "name"
			},
			{
				"content": "Displays the name of the printer connected to the router.",
				"title": "Printer Name",
				"type": "name"
			}
		],
		"TITLE": "Printer Server"
	},
	"pushService": {
		"CONTENT": [
			{
				"content": "With this feature, you can have e-mail sent to you informing you of the latest events that you are interested in, such as missed calls or voice mails.",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On <b>Push Notification via E-mail.</b>",
					"Select the event(s) you want to be informed of, Missed Calls or/and Voice Mails, and click Save.",
					{
						"children": [
							{
								"content": "E-mail Address - Specify the e-mail address from which the push notification is sent.",
								"type": "paragraph"
							},
							{
								"content": "Username - Enter the username of the e-mail account, usually the same as the e-mail address.",
								"type": "paragraph"
							},
							{
								"content": "E-mail Password - Enter the e-mail password for authentication.",
								"type": "paragraph"
							},
							{
								"content": "SMTP Server Address - Enter the SMTP server address of your e-mail account. Consult your e-mail service provider if you are not sure about the SMTP settings.",
								"type": "paragraph"
							},
							{
								"content": "SMTP Server Port - Enter the port number of the SMTP server. By default, SMTP uses port 25 which also supports STARTTLS, a command to encrypt connections. If you want to secure the communication between the sender and the receiver, use SMTP connections secured by SSL/TLS, default to port 465; or use SMTP connections secured by STARTTLS, default to port 587.",
								"type": "paragraph"
							},
							{
								"content": "SSL - Enable this feature if the SMTP server requires a secure connection.",
								"type": "paragraph"
							},
							{
								"content": "STARTTLS - This feature upgrades an existing insecure connection to a secure connection using SSL/TLS. Make sure the SMTP server supports STARTTLS before enabling this feature, or Push Service will not work.",
								"type": "paragraph"
							},
							{
								"content": "Test - Click to test the connection to the SMTP server. If the test fails, you should double-check your sender account settings.",
								"type": "paragraph"
							}
						],
						"content": "Configure the Sender Account Settings",
						"type": "paragraph"
					},
					"Enter the receiver e-mail address. It can be the same as the sender e-mail address.",
					"Click Save."
				],
				"title": "To configure Push Service",
				"type": "step"
			}
		],
		"TITLE": "Push Service"
	},
	"qos": {
		"CONTENT": [
			{
				"content": "This feature helps the router allocate upstream bandwidth to improve the network’s overall performance.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable <b>Upstream QoS</b>.",
					"Enter your total upstream bandwidth.",
					{
						"children": [
							{
								"content": "Select this if you want to ensure services in higher-priority queues. The router will process outgoing traffic from the highest-priority queue first, then from a lower-priority queue.",
								"display": "INCLUDE_HW_QOS_ECONET",
								"title": "PQ (Priority Queueing)",
								"type": "name"
							},
							{
								"content": "Select this if you want to balance traffic in queues proportional to their queue weight. The router will process more packets in a queue if the queue has a higher weight.",
								"display": "INCLUDE_HW_QOS_ECONET",
								"title": "WRR (Weighted Round Robin)",
								"type": "name"
							}
						],
						"content": "Select the scheduling strategy according to your needs:",
						"type": "paragraph"
					},
					"Save the settings."
				],
				"title": "To set up QoS:",
				"type": "step"
			}
		],
		"TITLE": "Quality of Service (QoS)"
	},
	"qosApp": {
		"CONTENT": [
			{
				"content": "This feature allows you to add classification rules to choose certain kinds of applications to enter a specific queue. You need to configure queues on the <b>Queue Settings</b> page first.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Specify a class name and keep the entry enabled.",
					"Select the applications to enter a queue.",
					"Select the direction of application traffic.",
					"Select a queue from the list of queues you configured on the <b>Queue Settings</b> page.",
					"Select the DSCP value to mark packets of the specified applications.",
					"Select the 802.1P priority to mark packets of the specified applications.",
					"(Optional) If you want to limit the rate and traffic amount of the applications, enable <b>Policer</b>, and set the maximum rate and burst traffic amount.",
					"Click <b>OK</b> to add the rule."
				],
				"title": "To add a classification rule",
				"type": "step"
			}
		],
		"TITLE": "Flow Classification"
	},
	"qosClsEdit": {
		"CONTENT": [
			{
				"content": "This page allows you to add classification rules to choose certain kind of packages to enter a queue. The classification of packages is based mainly on the differences of data link layer header, network layer header, transport layer header and so on.An option should be empty if you don't want to use it for a classification.",
				"type": "paragraph"
			},
			{
				"content": "Flow Classification List",
				"type": "title"
			},
			{
				"content": "Each classification has a unique name as its identification.",
				"title": "Class Name",
				"type": "name"
			},
			{
				"content": "Each packet can match only one flow classification. Matching is started from low order to high order.",
				"title": "Order",
				"type": "name"
			},
			{
				"content": "Classification will only take effect at packets ingressing from this interface.",
				"title": "Ingress interface",
				"type": "name"
			},
			{
				"content": "Ethernet protocol for classification.",
				"title": "Ether Type",
				"type": "name"
			},
			{
				"content": "Source mac address for classification.",
				"title": "Source MAC Address",
				"type": "name"
			},
			{
				"content": "Source mac mask for classification.",
				"title": "Source MAC Mask",
				"type": "name"
			},
			{
				"content": "Destination mac address for classification. Please note that only LAN mac address can take effect.",
				"title": "Destination MAC Address",
				"type": "name"
			},
			{
				"content": "Destination mac mask for classification.",
				"title": "Destination MAC Mask",
				"type": "name"
			},
			{
				"content": "Source ip address for classification.",
				"title": "Source IP Address",
				"type": "name"
			},
			{
				"content": "Source ip mask for classification.",
				"title": "Source IP Mask",
				"type": "name"
			},
			{
				"content": "Destination ip address for classification.",
				"title": "Destination IP Address",
				"type": "name"
			},
			{
				"content": "Destination ip mask for classification.",
				"title": "Destination IP Mask",
				"type": "name"
			},
			{
				"content": "Classification will only take effect at packets having this DSCP.",
				"title": "DSCP Check",
				"type": "name"
			},
			{
				"content": "Classification will only take effect at packets of this protocol.",
				"title": "Protocol",
				"type": "name"
			},
			{
				"content": "Classification will only take effect at packets engressing to this interface.",
				"title": "Engress Interface",
				"type": "name"
			},
			{
				"content": "Packets matching the classification will enter this queue.",
				"title": "Queue",
				"type": "name"
			},
			{
				"content": "Packets matching the classification will be marked at DSCP field.",
				"title": "Mark DSCP",
				"type": "name"
			},
			{
				"content": "Packets matching the classification will be marked at 802.1P field.",
				"title": "Mark 802.1P Priority",
				"type": "name"
			},
			{
				"content": "Set the maximum rate allowed for the flow.",
				"title": "Committed Rate",
				"type": "name"
			},
			{
				"content": "Set the maximum traffic amount allowed to be transmitted in case of a burst of traffic.",
				"title": "Committed Burst Size",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Enter a classification name.",
					"Select Order.",
					"Select ingress interface.",
					"Select ethernet type. (optional)",
					"Enter source MAC address. (optional)",
					"Enter source MAC address mask. (optional)",
					"Enter destination MAC address. (optional)",
					"Enter destination MAC address mask. (optional)",
					"Config extra settings about the ethernet type. (optional)",
					"Select a queue into which packets enter.",
					"Select DSCP mark value. (optional)",
					"Select 802.1P mark value. (optional)",
					"Select Enable this entry.",
					"Click OK to save Classification."
				],
				"title": "To add a new classification",
				"type": "step"
			},
			{
				"content": [
					"In the classification list, select the corresponding checkbox of the rules to be deleted and click Delete above the table to delete selected classifications, or click Delete icon to delete one classification."
				],
				"title": "To delete a classification",
				"type": "step"
			}
		],
		"TITLE": "Flow Classification"
	},
	"qosDatabase": {
		"CONTENT": [
			{
				"content": "We will release the latest database version on " + ($.getBrandConfig('url')) + ". You can download and update the router's database to extend its supported applications.",
				"type": "paragraph"
			},
			{
				"content": "Click Browse to locate the latest database file. Select it and click Upgrade to upgrade the database to the latest version.",
				"title": "New Database File",
				"type": "name"
			}
		],
		"TITLE": "Database Upgrade"
	},
	"qosList": {
		"CONTENT": [
			{
				"content": "This page allows you to manage your network with queues. With SP algorithm, you can define packets which is more important and get throught more quickly; with WRR algorithm, you can allocate quota of bandwith to certain kind of packets.",
				"type": "paragraph"
			},
			{
				"content": "Queue List",
				"type": "title"
			},
			{
				"content": "Each queue has a unique name as its identification.",
				"title": "Queue Name",
				"type": "name"
			},
			{
				"content": "Choose the interface this queue will manage.",
				"title": "Interface",
				"type": "name"
			},
			{
				"content": "allocate upstream bandwidth",
				"title": "Shaping",
				"type": "name"
			},
			{
				"content": "SP or WRR algorithm. " + ((INCLUDE_ADSLWAN || INCLUDE_VDSLWAN) ? 'When Interface is DSL, SP and WRR both exists, but SP is prior to WRR. ':'') + "",
				"title": "Scheduling Algorithm",
				"type": "name"
			},
			{
				"content": "Queue's packet get through network more quickly with higher precedence.Value of 1 is highest.It is only valid when algorithm is SP.",
				"title": "Precedence",
				"type": "name"
			},
			{
				"content": "It is the queue's Quota bandwidth, caculated as persentage of the total bandwidth. It is only valid when algorithm is WRR.",
				"title": "Weight (%)",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Enter a queue name.",
					"Select interface.",
					"Enter queue's Shaping rate.",
					"Select queue's precedence if queue's algorithm is SP.",
					"Enter queue's weight if queue's algorithm is WRR.",
					"Click OK to save queue."
				],
				"title": "To add a new queue",
				"type": "step"
			},
			{
				"content": [
					"In the queue list, select the corresponding checkbox of the queue to be deleted and click Delete above the table to delete multi queues, or click delete icon to delete one queue."
				],
				"title": "To delete a queue",
				"type": "step"
			},
			{
				"content": "['This item is available only when scheduling algorithm is WRR. Enable this if you want to force reserving bandwidth for the queue according to the specified weight regardless of its traffic amount.']",
				"title": "Enable Force Weight",
				"type": "name"
			}
		],
		"TITLE": "Queue Settings"
	},
	"qosSettings": {
		"CONTENT": [
			{
				"content": "The QoS (Quality of Service) helps to prioritize the Internet traffic based on the needs. You can specify the priority level for a device or an application in the QoS Rules List.",
				"type": "paragraph"
			},
			{
				"content": "Select the correct line type of your broadband connection.",
				"title": "Line Type",
				"type": "name"
			},
			{
				"content": "Displays the max upstream/downstream rate of packets transmitted through the WAN port in theory.",
				"title": "Max Upstream/Downstream Rate",
				"type": "name"
			},
			{
				"content": "Enter the maximum upload bandwidth provided by the ISP.",
				"title": "Upload Bandwidth",
				"type": "name"
			},
			{
				"content": "Enter the maximum download bandwidth provided by the ISP.",
				"title": "Download Bandwidth",
				"type": "name"
			},
			{
				"content": "The IPTV QoS helps to prioritize the IPTV traffic based on the IPTV Priority and the percentage of the corresponding priority configured in the Advanced section. By default, the IPTV Priority is high.",
				"display": "INCLUDE_IPTV==1",
				"title": "IPTV QoS",
				"type": "name"
			},
			{
				"content": "Specify the priority level for IPTV traffic.",
				"display": "INCLUDE_IPTV==1",
				"title": "IPTV Priority",
				"type": "name"
			},
			{
				"content": "The VoIP QoS helps to distribute specific bandwidth to the VoIP traffic. The distributed bandwidth varies depending on the model and software version of the router.",
				"display": "INCLUDE_VOIP==1",
				"title": "VoIP QoS",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Specify a percentage for the high/middle/low priority traffic.",
						"title": "High/Middle/Low Priority",
						"type": "name"
					},
					{
						"content": "Note <br>1. The maximum amount (percentage) of all priorities is 100%.<br>2. The percentage of the high/middle/low priority must meet the following requirement high > middle > low.",
						"type": "paragraph"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "QoS Rule List",
				"type": "title"
			},
			{
				"content": "Here you can add detailed QoS rules to proritize the Internet traffic.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select a priority type to add the QoS rule.<br>By Device - Click Scan to select the desired device, or manually enter a device name and its MAC address.<br>By Application - Select the desired application or customize an application by configuring the name, protocol and destination port (1-65535).  You can enter a single port or a port range (e.g. 21 or 36-105).",
					"Click Save."
				],
				"title": "To set up a QoS rule",
				"type": "step"
			},
			{
				"content": "Note You can drag a rule among different priority lists to change its priority.",
				"type": "paragraph"
			}
		],
		"TITLE": "QoS"
	},
	"qosShape": {
		"CONTENT": [
			{
				"content": "This page allows you to set Shaping Group rules including the Max Upstream and the Max Downstream, and choose whether to enable the rules. In Advance->QoS->Classification, you can apply the Shaping Group rules that have been set.",
				"type": "paragraph"
			}
		],
		"TITLE": "Shaping Group"
	},
	"qosShapeList": {
		"CONTENT": [
			{
				"content": "This page allows you to limit the user’s upload or download actions based on the Shaping Group rules that have been set. You can select the user to be limited by SSID, MAC, or IP. You can add filter rules and limitation rules in Flow Classification.",
				"type": "paragraph"
			},
			{
				"content": "Note: To make QoS work properly, the limitation mode added in Flow Classification need to be the same as that of Shape Mode.",
				"type": "paragraph"
			},
			{
				"content": "To add a new flow classification:",
				"type": "title"
			},
			{
				"content": [],
				"title": "Click Add.",
				"type": "step"
			},
			{
				"content": [],
				"title": "Create the Class name.",
				"type": "step"
			},
			{
				"content": [],
				"title": "Select the limitation mode (SSID, IP, or MAC).",
				"type": "step"
			},
			{
				"content": [
					"SSID: Select the Wi-Fi to be limited.",
					"IP: Select the IP address to be limited.",
					"MAC: Select the MAC address to be limited."
				],
				"title": "Configure the detailed parameters of limitation rules.",
				"type": "step"
			},
			{
				"content": [],
				"title": "Add Shaping Group rules that have been set in Advance->QoS->Shaping Group.",
				"type": "step"
			},
			{
				"content": [],
				"title": "Click OK to save.",
				"type": "step"
			}
		],
		"TITLE": "Classification"
	},
	"restart": {
		"CONTENT": [
			{
				"content": "The Reboot feature cleans the cache to enhance the running performance of the router. You can reboot the router manually or set it to reboot regularly.",
				"type": "paragraph"
			},
			{
				"content": "To reboot manually",
				"type": "title"
			},
			{
				"content": "Click Reboot and wait a few minutes for the router to restart.",
				"type": "paragraph"
			},
			{
				"content": "To reboot automatically",
				"type": "title"
			},
			{
				"content": [
					"Enable Reboot Schedule.",
					"Specify the Time when the router reboots and the Repeat Interval to decide how often it reboots.",
					"Click Save."
				],
				"title": "",
				"type": "step"
			}
		],
		"TITLE": "Reboot"
	},
	"restartSchedule": {
		"CONTENT": [
			{
				"content": "System rebooting helps clean the router’s cache to enhance its running performance. Click <b>Reboot</b> to restart the router immediately.",
				"section": "s_reboot",
				"type": "paragraph"
			},
			{
				"content": "Reboot Schedule",
				"section": "s_reboot_schedule",
				"type": "title"
			},
			{
				"content": [
					"Enable Reboot Schedule.",
					"Specify the Reboot Time when the router reboots and the Repeat Interval to decide how often it reboots.",
					"Click Save."
				],
				"section": "s_reboot_schedule",
				"title": "",
				"type": "step"
			}
		],
		"TITLE": "System Reboot"
	},
	"rip": {
		"CONTENT": [
			{
				"content": "Enable MD5 Authentication to enhance the rip RA packets security.",
				"title": "MD5 Authentication",
				"type": "name"
			},
			{
				"content": "Setting the MD5 Key ID 0 value.",
				"title": "MD5 Key ID 0",
				"type": "name"
			},
			{
				"content": "Setting the MD5 Key ID 1 value.",
				"title": "MD5 Key ID 1",
				"type": "name"
			},
			{
				"content": "the WAN interface name of the RIP rule table's entry used in.",
				"title": "Interface",
				"type": "name"
			},
			{
				"content": "the RIP version (RIPv1/RIPv2) of the RIP rule table's entry used.",
				"title": "Version",
				"type": "name"
			},
			{
				"content": "Enable it to make the RIP rule entry can accept the Router Advertisement.",
				"title": "AcceptRA",
				"type": "name"
			},
			{
				"content": "Enable it to make the RIP rule entry can send the Router Advertisement.",
				"title": "SendRA",
				"type": "name"
			},
			{
				"content": "Enable it to make the RIP rule entry active for IPv4.",
				"title": "Enabled",
				"type": "name"
			},
			{
				"content": "Enable it to make the RIP rule entry active for IPv6, which is also known as Ripng.",
				"title": "RipngEnabled",
				"type": "name"
			},
			{
				"content": "Click here to modify the RIP rule entry.",
				"title": "Modify",
				"type": "name"
			}
		],
		"TITLE": "RIP Settings"
	},
	"route": {
		"CONTENT": [
			{
				"content": "Static Routing is used to predetermine a fixed route for the network information packets to reach a specific host or network.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Enter an IP address in the Network Destination field to assign the static route for this entry.",
					"Enter a subnet mask in the Subnet Mask field to determine the network portion and host portion of the IP address.",
					"Enter a gateway IP address in the Gateway field to connect the router to the network or host.",
					"Select <b>LAN</b> or a <b>WAN</b> interface in the Interface field to specify the type of the Network Destination.",
					"Select <b>Enable This Entry</b>.",
					"Click <b>Save</b>."
				],
				"title": "To set up a static routing",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"type": "paragraph"
			}
		],
		"TITLE": "Static Routing"
	},
	"routeList": {
		"CONTENT": [
			{
				"content": "This page displays the system routing table",
				"type": "paragraph"
			}
		],
		"TITLE": "Routing Table"
	},
	"sectionSettings": {
		"CONTENT": [
			{
				"content": "This page allows you to set the permission to access each function page for users with different roles.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"In Page Name, search the function page to be limited.",
					"If the function page selected in step 2 is divided into smaller sections, you can choose the sections at Section Name for more detailed management. If the selected function page doesn’t have smaller a section, only one option All will show in Section Name, which is unselectable.",
					"In Role, select the user (User, Remote, or Admin) to whom you want to apply the new section setting.",
					"In Limit, select the limitation mode. Visibility means the user can’t view the corresponding function page. Editability means the user can view the corresponding function page, but can’t edit it. Limitability is for the section chosen in step 3, which means the user can’t view the corresponding section.",
					"Click OK to save."
				],
				"title": "To add a new section setting:",
				"type": "step"
			}
		],
		"TITLE": "Section Settings"
	},
	"sessionTimeout": {
		"CONTENT": [
			{
				"content": "This page allows you to set the session timeout for system connection.",
				"type": "paragraph"
			},
			{
				"content": "Toggle On to enable Session Timeout Settings feature.",
				"title": "Enable Session Timeout Settings",
				"type": "name"
			},
			{
				"content": "After the specified time, if the established TCP connection is not active, the connection will be cleared. The default value is 432000 seconds.",
				"title": "TCP Session Timeout",
				"type": "name"
			},
			{
				"content": "After the specified time, if the UDP connection does not respond, the connection will be cleared. The default value is 30 seconds.",
				"title": "UDP Session Timeout",
				"type": "name"
			},
			{
				"content": "After the specified time, for the established UDP streams, the connections will be cleared. The default value is 180 seconds.",
				"title": "UDP Stream Timeout",
				"type": "name"
			}
		],
		"TITLE": "Session Timeout Settings"
	},
	"sfpWan": {
		"CONTENT": [
			{
				"content": "You can set up an Internet connection and modify settings in the existing connection on this page.",
				"type": "paragraph"
			},
			{
				"content": "<br><br>Select the Internet Connection Type and enter the corresponding parameters.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "Enter the priority value provided by your internet service provider.",
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"title": "Priority (0-7)",
				"type": "name"
			},
			{
				"content": "Enter the multicast VLAN ID provided by your internet service provider.",
				"display": "(INCLUDE_ADSLWAN || INCLUDE_PON_GPON)",
				"title": "Multicast VLAN (" + (INCLUDE_WAN_VLAN_ID_MIN) + " - " + (INCLUDE_WAN_VLAN_ID_MAX) + ")",
				"type": "name"
			},
			{
				"content": "Advanced Internet Config",
				"type": "title"
			},
			{
				"content": "You can enable PPPoE Internet, and set the PPPoE username prefix and suffix.",
				"type": "paragraph"
			},
			{
				"content": "When enabled, you can set the PPPoE username prefix and suffix.",
				"title": "Enable PPPoE Internet Domain",
				"type": "name"
			},
			{
				"content": "You can set the PPPoE username prefix.",
				"title": "PPPoE Username Prefix",
				"type": "name"
			},
			{
				"content": "You can set the PPPoE username suffix.",
				"title": "PPPoE Username Suffix",
				"type": "name"
			},
			{
				"content": "WAN Lock",
				"display": "$.userType == 'Admin'",
				"type": "title"
			},
			{
				"content": "When enabled, you can specify the IP range that is allowed to access the internet. If the IP obtained after the WAN dial-up is within the range, the connection can access the internet. If it is not within the range, the connection will be disabled.",
				"display": "$.userType == 'Admin'",
				"type": "paragraph"
			},
			{
				"content": "Default Gateway",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"type": "title"
			},
			{
				"content": "Set the mode of default gateway for IPv4 and IPv6",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"type": "paragraph"
			},
			{
				"content": "Auto The device automatically selects the prior connection (such as Ewan and MBB , MBB is prior).",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "Created WAN connection entry name Specify a created Internet type connection as the default route.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "WAN Priority",
				"type": "name"
			},
			{
				"content": "Set the DNS lookup domain name for networking detection.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "DNS lookup",
				"type": "name"
			},
			{
				"content": "Set the IPv4 address of networking detection Ping.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "IPv4 Ping",
				"type": "name"
			},
			{
				"content": "Set the IPv6 address of networking detection Ping.",
				"display": "INCLUDE_DEFAULT_GATEWAY == 1",
				"title": "IPv6 Ping",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Dynamic IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a DHCP server connection by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCP server from the ISP.",
				"title": "IP Address/Subnet Mask/Default Gateway",
				"type": "name"
			},
			{
				"content": "Click to get new IP parameters from the DHCP server.",
				"display": "INCLUDE_ETHERNET_MULTI_WAN == 0",
				"title": "Renew",
				"type": "name"
			},
			{
				"content": "Click to release all IP addresses assigned by the DHCP server.",
				"display": "INCLUDE_ETHERNET_MULTI_WAN == 0",
				"title": "Release",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCPv6 server from the ISP.",
				"title": "IPv6 Address/Prefix Length/IPv6 Default Gateway",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.",
						"title": "Get IP Using Unicast DHCP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Address",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					},
					{
						"content": "Enter a value into this field to specify the host name of the router.",
						"title": "Host Name",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Static IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a specific (fixed) IP address, subnet mask, default gateway, and DNS parameters by your ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP.",
				"title": "IP Address/Subnet Mask/Default Gateway/Primary DNS/Secondary DNS",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP.",
				"title": "IPv6 Address/Prefix Length/IPv6 Default Gateway/Primary DNS/Secondary DNS",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type PPPoE",
				"type": "title"
			},
			{
				"content": "Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername",
				"title": "Enable Internet Domain",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"title": "Username/Password/Confirm Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this if the IP address and Subnet Mask are assigned automatically by your ISP.",
						"title": "Dynamic IP",
						"type": "name"
					},
					{
						"content": "Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.",
						"title": "Static IP",
						"type": "name"
					}
				],
				"title": "Secondary Connection (Dynamic IP or Static IP)",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"title": "On Demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).",
						"title": "Manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "If Auto (default), the router automatically determines the authentication type used by the ISP.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.",
						"title": "PAP",
						"type": "name"
					},
					{
						"content": "If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.",
						"title": "CHAP",
						"type": "name"
					},
					{
						"content": "If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.",
						"title": "MS-CHAP",
						"type": "name"
					}
				],
				"content": "Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion. If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.",
						"title": "Service Name/Access Concentrator Name",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.",
								"type": "paragraph"
							}
						],
						"content": "The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.",
						"title": "Use the IP Specified by ISP",
						"type": "name"
					},
					{
						"content": "Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.",
						"title": "Echo Request Interval",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Addresses",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IPv6 addresses, enable Use the IPv6 Addresses Specified by ISP and enter the addresses into the ISP Specified IPv6 Address and ISP Specified IPv6 Gateway fields.",
						"title": "Use the IPv6 Addresses Specified by ISP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Bridge",
				"type": "title"
			},
			{
				"content": "Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.",
				"type": "paragraph"
			},
			{
				"content": "Internet Connection Type L2TP/PPTP",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"type": "title"
			},
			{
				"content": "Select this type if you connect to an L2TP/PPTP VPN Server and are provided with a username, password, and IP Address/Domain Name of the server by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "L2TP/PPTP",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "These parameters will be automatically assigned by the DHCP server from your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "IP Address/Primary DNS",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this if the IP address and Subnet Mask are assigned automatically by your ISP.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Dynamic IP",
						"type": "name"
					},
					{
						"content": "Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Static IP",
						"type": "name"
					}
				],
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Secondary Connection (Dynamic IP or Static IP)",
				"type": "name"
			},
			{
				"content": "Enter the VPN server's IP address or domain name provided by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "VPN Server IP/Domain Name",
				"type": "name"
			},
			{
				"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is 1460 Bytes(1420 for PPTP). Do not change the default MTU size unless required by your ISP.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "MTU Size",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Always On",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Connect on demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button.This mode also supports the Max Idle Time function. Enter a Max Idle Time (in minutes) to specify the maximum time the Internet connection can be inactive before it is terminated. The default value is 15 minutes. If you want the Internet connection remains active at all time, enter 0 (zero).",
						"display": "INCLUDE_PPTP || INCLUDE_L2TP",
						"title": "Connect manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"display": "INCLUDE_PPTP || INCLUDE_L2TP",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"content": "MAC Clone",
				"type": "title"
			},
			{
				"content": "Select the appropriate MAC Clone method as you need.",
				"type": "paragraph"
			},
			{
				"content": "Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.",
				"title": "Do NOT Clone MAC Address",
				"type": "name"
			},
			{
				"content": "Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.",
				"title": "Clone Current Computer MAC Address",
				"type": "name"
			},
			{
				"content": "Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.",
				"title": "Use Custom MAC Address",
				"type": "name"
			},
			{
				"content": "Interface Binding",
				"type": "title"
			},
			{
				"content": "Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.",
				"type": "paragraph"
			}
		],
		"TITLE": "Internet Setup"
	},
	"smarthomeDU": {
		"CONTENT": [
			{
				"content": "On this page, you can install the applications.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Enter an URL that links to the application.",
					"Enter the container’s UUID (Universally Unique Identifier).",
					"If the URL requires a username and password to download applications, you need to enter them. If the URL doesn’t require a username or password, leave them blank.",
					"Click OK to save."
				],
				"title": "To install an application:",
				"type": "step"
			}
		],
		"TITLE": "Deployment Unit"
	},
	"smarthomeEE": {
		"CONTENT": [
			{
				"content": "This page allows you turn on/off the TPEE function.TPEE allows user to download and install the applications.",
				"type": "paragraph"
			}
		],
		"TITLE": "TPEE"
	},
	"smarthomeEU": {
		"CONTENT": [
			{
				"content": "This page allows you to start or stop the applications.",
				"type": "paragraph"
			}
		],
		"TITLE": "Execution Unit"
	},
	"snmp": {
		"CONTENT": [
			{
				"content": "SNMP (Simple Network Management Protocol) allows management applications to retrieve status updates and statistics from the SNMP agent within this device.",
				"type": "paragraph"
			},
			{
				"content": "Toggle On to enable the built-in SNMP agent that allows the router to operate as the operational role in receiving and processing of SNMP messages, sending responses to the SNMP manager, and triggering SNMP traps when an event occurs.",
				"title": "SNMP Agent/SNMP Agent for WAN",
				"type": "name"
			},
			{
				"content": "Displays the default public community string that protects the router from unauthorized access.",
				"title": "Read-only Community",
				"type": "name"
			},
			{
				"content": "Displays the default read and write community string that protects the router from unauthorized changes.",
				"title": "Write Community",
				"type": "name"
			},
			{
				"content": "Displays the administratively-assigned name for this managed device.",
				"title": "System Name",
				"type": "name"
			},
			{
				"content": "Displays the textual description of the managed device.  This value should include the full name and version identification of the system's hardware type, software operating-system, and networking software.",
				"title": "System Description",
				"type": "name"
			},
			{
				"content": "Displays the physical location of this device (e.g. telephone closet, 3rd floor).",
				"title": "System Location",
				"type": "name"
			},
			{
				"content": "Displays the textual identification of the contact person for this managed device, together with information on how to contact this person.",
				"title": "System Contact",
				"type": "name"
			},
			{
				"content": "Displays the IP address of the host to receive the traps.",
				"title": "Trap Manager IP",
				"type": "name"
			}
		],
		"TITLE": "SNMP Settings"
	},
	"softup": {
		"CONTENT": [
			{
				"content": "Firmware Upgrade updates the router's firmware with new features and/or bug fixes. It's recommended that you upgrade the router with the latest firmware file to ensure optimal performance.",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"type": "paragraph"
			},
			{
				"content": "<b>Noticing the following will help you avoid an upgrade failure</b>",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"type": "paragraph"
			},
			{
				"content": [
					"Make sure that you have a stable connection between the router and the computer. It's NOT recommended that you upgrade the firmware wirelessly.",
					"Make sure that you have removed all USB devices connected to the router.",
					"Remember to back up the router's configuration file."
				],
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"title": "Before upgrading",
				"type": "step"
			},
			{
				"content": [],
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"title": "While upgrading",
				"type": "step"
			},
			{
				"content": "Keep the router POWERED ON until the upgrade completes.",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"type": "paragraph"
			},
			{
				"content": "To auto update firmware online",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_online_autoup",
				"type": "title"
			},
			{
				"content": [
					"Make sure your router is set to <b>Get from the Internet</b> in <b>Time Settings</b>.",
					"Enable <b>Auto Update</b> and set the update time period."
				],
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_online_autoup",
				"title": "Auto Update allows your router to automatically update to the latest firmware that provides better network performance.",
				"type": "step"
			},
			{
				"content": "To upgrade the firmware online",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_online_upgrad",
				"type": "title"
			},
			{
				"content": "Click <b>Check for Upgrades</b>. If a new firmware is displayed, click <b>Upgrade</b> and click <b>Yes</b> when prompted, then the router will automatically download the latest firmware file and upgrade.",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_online_upgrad",
				"type": "paragraph"
			},
			{
				"content": "To upgrade the firmware manually",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_local_upgrade",
				"type": "title"
			},
			{
				"content": [
					"Click <b>Support</b> at the bottom of the page and download the latest firmware to the computer. Please make sure that the firmware file you are going to download matches with the router's hardware version as shown on the page.",
					"Click <b>Browse</b> and select the downloaded firmware file.",
					"Click <b>Upgrade</b>."
				],
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_local_upgrade",
				"title": "",
				"type": "step"
			},
			{
				"content": "The firmware upgrade takes a few minutes to complete. The router will automatically reboot when the firmware upgrade is finished.",
				"display": "'INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1",
				"section": "s_local_upgrade",
				"type": "paragraph"
			},
			{
				"content": "Before upgrading the firmware of the router,you will need to download the latest firmware update from the <a href='http://" + ($.getBrandConfig('url')) + "/en/" + ($.getBrandConfig('urlDownload')) + "'>" + ($.getBrandConfig('name')) + " Download Center page</a> to your computer.",
				"display": "!('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)",
				"section": "s_local_upgrade",
				"type": "paragraph"
			},
			{
				"content": [
					"Make sure the latest firmware file is matched with the hardware version (as shown under the <b>Firmware Upgrade</b> page).",
					"Make sure that you have a stable connection between the router and your computer. It is <b>NOT</b> recommended to upgrade the firmware wirelessly.",
					"Make sure you have remove all the USB storage devices connected to the router before the firmware upgrade to prevent data loss.",
					"Back up your router configuration.",
					"Do not turn off the Router during the firmware upgrade."
				],
				"display": "!('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)",
				"section": "s_local_upgrade",
				"title": "<b>IMPORTANT</b> To prevent upgrade failure, please note the following",
				"type": "step"
			},
			{
				"content": [
					"Click <b>Browse</b>.",
					"Locate and select the downloaded firmware file.",
					"Click <b>Upgrade</b>."
				],
				"display": "!('INCLUDE_CLOUD' in window && INCLUDE_CLOUD == 1)",
				"section": "s_local_upgrade",
				"title": "To upgrade the router's firmware",
				"type": "step"
			}
		],
		"TITLE": "Firmware Upgrade"
	},
	"stat": {
		"CONTENT": [
			{
				"content": "Toggle On to enable Traffic Statistics feature.",
				"section": "s_traffic_statistics",
				"title": "Enable Traffic Statistics",
				"type": "name"
			},
			{
				"content": "Update statistics at every set interval.",
				"section": "s_traffic_statistics",
				"title": "Statistics Interval",
				"type": "name"
			},
			{
				"content": "Traffic Statistics List",
				"section": "s_traffic_statistics_list",
				"type": "title"
			},
			{
				"content": "The IP and MAC addresses of the connected clients.",
				"section": "s_traffic_statistics_list",
				"title": "IP/MAC Address",
				"type": "name"
			},
			{
				"content": "The total number of packets received and transmitted by the router.",
				"section": "s_traffic_statistics_list",
				"title": "Total Packets",
				"type": "name"
			},
			{
				"content": "The total number of bytes received and transmitted by the router.",
				"section": "s_traffic_statistics_list",
				"title": "Total Bytes",
				"type": "name"
			},
			{
				"content": "The total number of packets received and transmitted at a specific time interval in seconds.",
				"section": "s_traffic_statistics_list",
				"title": "Current Packets",
				"type": "name"
			},
			{
				"content": "The total number of bytes received and transmitted at a specific time interval in seconds.",
				"section": "s_traffic_statistics_list",
				"title": "Current Bytes",
				"type": "name"
			},
			{
				"content": "Displays the current transmission rate of the ICMP packets transmitted through the WAN port over the maximum transmission rate per second.",
				"section": "s_traffic_statistics_list",
				"title": "Current ICMP Tx",
				"type": "name"
			},
			{
				"content": "Displays the current transmission rate of the UDP packets transmitted through the WAN port over the maximum transmission rate per second.",
				"section": "s_traffic_statistics_list",
				"title": "Current UDP Tx",
				"type": "name"
			},
			{
				"content": "Displays the current transmission rate of the TCP SYN packets transmitted through the WAN port over the maximum transmission rate per second.",
				"section": "s_traffic_statistics_list",
				"title": "Current SYN Tx",
				"type": "name"
			},
			{
				"content": "Click the <b>Trash</b> icon to delete the corresponding statistics.",
				"section": "s_traffic_statistics_list",
				"title": "Modify",
				"type": "name"
			},
			{
				"content": "Click to update the statistic information on the page.",
				"section": "s_traffic_statistics_list",
				"title": "Refresh",
				"type": "name"
			},
			{
				"content": "Click to reset all statistic values in the list to zero.",
				"section": "s_traffic_statistics_list",
				"title": "Reset",
				"type": "name"
			},
			{
				"content": "Click to delete all statistic information in the list.",
				"section": "s_traffic_statistics_list",
				"title": "Delete All",
				"type": "name"
			}
		],
		"TITLE": "Traffic Statistics"
	},
	"status": {
		"CONTENT": [
			{
				"content": "You can see the basic informations on this page.",
				"type": "paragraph"
			},
			{
				"content": "Mobile",
				"display": "INCLUDE_LTEWAN == 1",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'The name of the Mobile Service Provider.':'The name of the internet service provider.') + "",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "" + (window['INCLUDE_WISP_DE']?'Mobile Service Provider':'ISP') + "",
				"type": "name"
			},
			{
				"content": "The current network type of the internet service.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Network Type",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Wireless band':'The band the network is working on.') + "",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Band",
				"type": "name"
			},
			{
				"content": "The total data used. If <b>Data Limit</b> is enabled, the total data allowance and the data left will be displayed here.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Data",
				"type": "name"
			},
			{
				"content": "The current upload speed.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Upload Speed",
				"type": "name"
			},
			{
				"content": "The current download speed.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Download Speed",
				"type": "name"
			},
			{
				"content": "The current status of the SIM card.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "SIM Card Status",
				"type": "name"
			},
			{
				"content": "The current signal strength of the network.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Signal Strength",
				"type": "name"
			},
			{
				"content": "The current RSRP (Reference Signals Received Power) value. It is a measurement of the received power level in an LTE cell network.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "RSRP",
				"type": "name"
			},
			{
				"content": "The current RSRQ (Reference Signal Receiving Quality) value. It is a measurement of the received quality.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "RSRQ",
				"type": "name"
			},
			{
				"content": "The current SNR (Signal to Noise Ratio) value. It is a measure that compares the level of a desired signal to the level of background noise.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "SNR",
				"type": "name"
			},
			{
				"content": "Mobile Country Code. Indicates the home country of the SIM card or current network.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "MCC",
				"type": "name"
			},
			{
				"content": "Mobile Network Code. Indicates the home region of the SIM card or current network.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "MNC",
				"type": "name"
			},
			{
				"content": "International Mobile Subscriber Identity. An IMSI is a number that identifies a cellphone plan subscriber. Usually stored on SIM card.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "IMSI",
				"type": "name"
			},
			{
				"content": "Integrated Circuit Card ID , a globally unique serial number that identifies the SIM card. a 19- or 20-digit number that’s typically printed on the back of a SIM card.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "ICCID",
				"type": "name"
			},
			{
				"content": "Mobile Station Integrated Services Digital Network. It is the phone number which identifies a device during calls or data sessions.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "MSISDN",
				"type": "name"
			},
			{
				"content": "Cell Identifier, the Cell ID of the current cell.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Cell ID",
				"type": "name"
			},
			{
				"content": "Physical Cell Identifier, PCI of the current cell.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "PCI",
				"type": "name"
			},
			{
				"content": "Tracking Area Code, the TAC of the current cell.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "TAC",
				"type": "name"
			},
			{
				"content": "Uplink MCS(Modulation and Coding Scheme)，higher MCS means higher transmission efficiency, which is related to network signal quality.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "UL MCS",
				"type": "name"
			},
			{
				"content": "Downlink MCS(Modulation and Coding Scheme)，higher MCS means higher transmission efficiency, which is related to network signal quality.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "DL MCS",
				"type": "name"
			},
			{
				"content": "The bandwidth which is used for transmission of signals from the device to the base station.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Uplink Bandwidth",
				"type": "name"
			},
			{
				"content": "The bandwidth which is used for transmission of signals from the base station to the device.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Downlink Bandwidth",
				"type": "name"
			},
			{
				"content": "The frequency which is used for transmission of signals from the device to the base station.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Uplink Frequency",
				"type": "name"
			},
			{
				"content": "The frequency which is used for transmission of signals from the base station to the device.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "Downlink Frequency",
				"type": "name"
			},
			{
				"content": "Transmission Power of the PUCCH (Physical Uplink Control Channel). It is a measurement of the transmission power of the device.",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "PUCCH TXP:",
				"type": "name"
			},
			{
				"content": "E-UTRA ARFCN(Absolute Radio Frequency Channel Number).",
				"display": "INCLUDE_LTEWAN == 1",
				"title": "E-ARFCN",
				"type": "name"
			},
			{
				"content": "SS reference signal received power. It is a measurement of the received power level in a NR cell network.",
				"display": "INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1",
				"title": "SS-RSRP",
				"type": "name"
			},
			{
				"content": "SS reference signal received quality. It is a measurement of the received quality in a NR cell network.",
				"display": "INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1",
				"title": "SS-RSRQ",
				"type": "name"
			},
			{
				"content": "SS Signal to Interference and Noise Ratio.",
				"display": "INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1",
				"title": "SS-SINR",
				"type": "name"
			},
			{
				"content": "5G NR ARFCN(Absolute Radio Frequency Channel Number).",
				"display": "INCLUDE_LTEWAN_TECH_NR5G == 1 && INCLUDE_LTEWAN == 1",
				"title": "NR-ARFCN",
				"type": "name"
			},
			{
				"content": "Internet",
				"type": "title"
			},
			{
				"content": "Displays relevant information about the Internet connection.",
				"type": "paragraph"
			},
			{
				"content": "Select either IPv4 or IPv6 to display the corresponding parameters.",
				"title": "IPv4 | IPv6",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'WiFi':'Wireless') + "",
				"type": "title"
			},
			{
				"content": "Displays relevant information about the wireless network.",
				"type": "paragraph"
			},
			{
				"content": "Select either 2.4GHz or 5GHz to display the corresponding parameters.",
				"display": "INCLUDE_WIFI_6G != 1",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "Select either 2.4GHz, 5GHz or 6GHz to display the corresponding parameters.",
				"display": "INCLUDE_WIFI_6G == 1",
				"title": "2.4GHz | 5GHz | 6GHz",
				"type": "name"
			},
			{
				"content": "Select MLO to display the corresponding parameters.",
				"display": "INCLUDE_WIFI_MLO == 1",
				"title": "MLO",
				"type": "name"
			},
			{
				"content": "LAN",
				"type": "title"
			},
			{
				"content": "Displays information about the Ethernet (LAN) ports.",
				"type": "paragraph"
			},
			{
				"content": "Select either IPv4 or IPv6 to display the corresponding parameters.",
				"title": "IPv4 | IPv6",
				"type": "name"
			},
			{
				"content": "Multi-SSID",
				"display": "INCLUDE_CPU_MEMORY_DISPLAY == 0",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Displays relevant information about the multi-ssid WiFi network.':'Displays relevant information about the multi-ssid wireless network.') + "",
				"display": "INCLUDE_CPU_MEMORY_DISPLAY == 0",
				"type": "paragraph"
			},
			{
				"content": "Select either 2.4GHz or 5GHz to display the corresponding parameters.",
				"display": "INCLUDE_CPU_MEMORY_DISPLAY == 0",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "Performance",
				"display": "INCLUDE_CPU_MEMORY_DISPLAY == 1",
				"type": "title"
			},
			{
				"content": "Displays usage about CPU and memory in percentage.",
				"display": "INCLUDE_CPU_MEMORY_DISPLAY == 1",
				"type": "paragraph"
			},
			{
				"content": "DSL",
				"display": "$.sysMode == 'DSL'",
				"type": "title"
			},
			{
				"content": "Displays information about the DSL connection.",
				"display": "$.sysMode == 'DSL'",
				"type": "paragraph"
			},
			{
				"content": "PON",
				"display": "$.sysMode == 'PON'",
				"type": "title"
			},
			{
				"content": "Displays information about the PON connection.",
				"display": "$.sysMode == 'PON'",
				"type": "paragraph"
			}
		],
		"TITLE": "Status"
	},
	"sysMode": {
		"CONTENT": [
			{
				"content": "Select the router's operation mode according to your network environment.",
				"type": "paragraph"
			},
			{
				"content": "Enables multi-users to share Internet via xDSL using its xDSL port and share it wirelessly over the crystal clear 5GHz band and the 2.4GHz band.",
				"title": "DSL Modem Router Mode",
				"type": "name"
			},
			{
				"content": "Enables multi-users to share a 3G or 4G Internet connection using a compatible SIM card.",
				"display": "INCLUDE_USB_3G_DONGLE",
				"title": "3G/4G Router Mode",
				"type": "name"
			},
			{
				"content": "Enables multi-users to share Internet via Ethernet WAN (EWAN) using its interchangeable LAN4/WAN port and share it wirelessly over the crystal clear 5GHz band and the 2.4GHz band.",
				"title": "Wireless Router Mode",
				"type": "name"
			}
		],
		"TITLE": "Operation Mode"
	},
	"time": {
		"CONTENT": [
			{
				"content": "Time Settings allows you to configure the system time and Daylight Saving Time for the router. Once the system time is modified, it will be applied to time-based functions and configurations such as Parental Controls.",
				"display": "WEB_INCLUDE_DST",
				"section": "s_system_time",
				"type": "paragraph"
			},
			{
				"content": "Time Settings allows you to configure the system time for the router. Once the system time is modified, it will be applied to time-based functions and configurations such as Parental Controls.",
				"display": "!WEB_INCLUDE_DST",
				"section": "s_system_time",
				"type": "paragraph"
			},
			{
				"content": "System Time",
				"section": "s_system_time",
				"type": "title"
			},
			{
				"content": "Selected by default, Get from the Internet allows you to get the system time from the Internet.",
				"section": "s_system_time",
				"type": "paragraph"
			},
			{
				"content": [
					"Select the local Time Zone from the drop-down menu.",
					"In the NTP Server I field, enter the IP address or domain name of the desired NTP Server. (Optional)",
					"In the NTP Server II field, enter the IP address or domain name of the second NTP Server. (Optional)",
					"Click Get from the Internet.",
					"Click Save."
				],
				"section": "s_system_time",
				"title": "To get time from the Internet",
				"type": "step"
			},
			{
				"content": "Get from PC allows you to get the system time from the PC. Please confirm the PC time before configuration.",
				"section": "s_system_time",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Get from PC and Click Save."
				],
				"section": "s_system_time",
				"title": "To get time from PC",
				"type": "step"
			},
			{
				"content": "If the device cannot automatically obtain time from the Internet or PC, you can manually configure the system time.",
				"section": "s_system_time",
				"type": "paragraph"
			},
			{
				"content": [
					"Enter your local date in MM/DD/YY into the Date field.",
					"Choose your local time from the drop-down list (In 24-hour clock format, e.g. 16:00:00 is 04:00PM).",
					"Click Save."
				],
				"section": "s_system_time",
				"title": "To manually set time",
				"type": "step"
			},
			{
				"content": "Daylight Saving Time",
				"display": "WEB_INCLUDE_DST",
				"section": "s_daylight_saving_time",
				"type": "title"
			},
			{
				"content": "This feature can automatically synchronize the system time with daylight saving time.",
				"display": "WEB_INCLUDE_DST",
				"section": "s_daylight_saving_time",
				"type": "paragraph"
			},
			{
				"content": [
					"Select Enable Daylight Saving Time.",
					"Specify a time period of the daylight saving time in the local time zone.",
					"Click Save."
				],
				"display": "WEB_INCLUDE_DST",
				"section": "s_daylight_saving_time",
				"title": "To set up Daylight Saving Time",
				"type": "step"
			}
		],
		"TITLE": "Time Settings"
	},
	"tpee": {
		"CONTENT": [
			{
				"content": "This page allows you turn on/off the TPEE function.TPEE allows user to download and install the applications.",
				"type": "paragraph"
			}
		],
		"TITLE": "TPEE"
	},
	"tr369": {
		"CONTENT": [
			{
				"content": "TR369, also known as User Services Platform (USP), allows USP Controller to remotely manage home network devices, performing software upgrades, automatic configuration, network diagnostics, etc. You may configure this function under your ISP's instructions.",
				"section": "s_tr369",
				"type": "paragraph"
			},
			{
				"content": "TR369 Configurations",
				"section": "s_tr369",
				"type": "title"
			},
			{
				"content": "There are two different TR369 Connection Types currently, which require different TR369 configuration parameters.",
				"section": "s_tr369",
				"type": "paragraph"
			},
			{
				"content": "MQTT",
				"section": "s_tr369",
				"type": "title"
			},
			{
				"content": "MQTT (Message Queuing Telemetry Transport) is a lightweight broker-based publish/subscribe messaging protocol, which provides real-time and reliable messaging services for connecting remote devices with minimal code and low bandwidth requirements.",
				"section": "s_tr369",
				"type": "paragraph"
			},
			{
				"content": "Enter the TR369 connection name to identify a TR369 configuration, which is a required and unique parameter.",
				"section": "s_tr369",
				"title": "TR369 Connection Name",
				"type": "name"
			},
			{
				"content": "Enter the IP address or domain name of the MQTT Server which is provided by your ISP.",
				"section": "s_tr369",
				"title": "MQTT Server Domain Name",
				"type": "name"
			},
			{
				"content": "Enter the port to connect MQTT Server.",
				"section": "s_tr369",
				"title": "MQTT Server Port",
				"type": "name"
			},
			{
				"content": "Enter the username and password for authenticating the MQTT client when connecting to the MQTT broker.",
				"section": "s_tr369",
				"title": "Username & Password",
				"type": "name"
			},
			{
				"content": "Agent Endpoint ID is the unique USP identifier for this USP Agent, which is generated automatically and can not be modified.",
				"section": "s_tr369",
				"title": "Agent Endpoint ID",
				"type": "name"
			},
			{
				"content": "Enter the topic name the agent needs to be configured.",
				"section": "s_tr369",
				"title": "Agent MQTT Topic",
				"type": "name"
			},
			{
				"content": "Enter the unique USP identifier for this USP Controller.",
				"section": "s_tr369",
				"title": "Controller Endpoint ID",
				"type": "name"
			},
			{
				"content": "Enter the topic name the USP Controller has subscribed to.",
				"section": "s_tr369",
				"title": "Controller MQTT Topic",
				"type": "name"
			},
			{
				"content": "WebSocket",
				"section": "s_tr369",
				"type": "title"
			},
			{
				"content": "WebSocket is a communication protocol designed to establish a persistent bidirectional communication channel between a client and a server.",
				"section": "s_tr369",
				"type": "paragraph"
			},
			{
				"content": "Enter the TR369 connection name to identify a TR369 configuration, which is a required and unique parameter.",
				"section": "s_tr369",
				"title": "TR369 Connection Name",
				"type": "name"
			},
			{
				"content": "Agent Endpoint ID is the unique USP identifier for this USP Agent, which is generated automatically and can not be modified.",
				"section": "s_tr369",
				"title": "Agent Endpoint ID",
				"type": "name"
			},
			{
				"content": "Enter the service path that is provided by the WebSocket Server in TR369 agent to exchange USP messages.",
				"section": "s_tr369",
				"title": "Agent Path",
				"type": "name"
			},
			{
				"content": "Enter the port number used by the WebSocket Server in TR369 agent to receive USP messages.",
				"section": "s_tr369",
				"title": "Agent Port",
				"type": "name"
			},
			{
				"content": "When this button is enabled, encryption must be used for all connections to the WebSocket Server in TR369 agent.",
				"section": "s_tr369",
				"title": "Agent Enable Encryption",
				"type": "name"
			},
			{
				"content": "Enter the unique USP identifier for this USP Controller.",
				"section": "s_tr369",
				"title": "Controller Endpoint ID",
				"type": "name"
			},
			{
				"content": "Enter the hostname or IP Address of the Controller’s WebSocket server.",
				"section": "s_tr369",
				"title": "Controller Host",
				"type": "name"
			},
			{
				"content": "Enter the service path that is provided by the Controller’s WebSocket server to exchange USP messages.",
				"section": "s_tr369",
				"title": "Controller Path",
				"type": "name"
			},
			{
				"content": "Enter the port number used by the Controller’s WebSocket server to receive USP messages.",
				"section": "s_tr369",
				"title": "Controller Port",
				"type": "name"
			},
			{
				"content": "When this button is enabled, encryption must be used for this connection to Controller’s WebSocket Server.",
				"section": "s_tr369",
				"title": "Controller Enable Encryption",
				"type": "name"
			},
			{
				"content": "Operate TR369 Settings",
				"section": "s_tr369",
				"type": "title"
			},
			{
				"content": "Operations are allowed in TR369 Settings.",
				"section": "s_tr369",
				"type": "paragraph"
			},
			{
				"content": "Please add and modify TR369 Connections according to the configuration provided by your ISP.",
				"section": "s_tr369",
				"title": "Add & Modify TR369 Configurations",
				"type": "name"
			},
			{
				"content": "This is used to turn on and turn off a TR369 remote management connection.",
				"section": "s_tr369",
				"title": "Enable & Disable TR369 Connections",
				"type": "name"
			},
			{
				"content": "Please delete the connection only if absolutely necessary.",
				"section": "s_tr369",
				"title": "Delete TR369 Configurations",
				"type": "name"
			}
		],
		"TITLE": "TR369 Settings"
	},
	"trafficCtrl": {
		"CONTENT": [
			{
				"content": "Bandwidth Control allows you to configure the Upstream Bandwidth and Downstream Bandwidth of the network, and the combined throughput should not exceed 1000000 Kbps. For optimal bandwidth control, please select the correct Line Type and consult your ISP for the total allowed bandwidth for upstream and downstream.",
				"section": "s_bandwidth_control",
				"type": "paragraph"
			},
			{
				"content": [
					"Enable Bandwidth Control.",
					"Select the correct Line Type of your broadband connection.",
					"Enter the total upload and download speed through the WAN port in the Total Upstream Bandwidth and Total Downstream Bandwidth field",
					{
						"children": [
							{
								"content": "Enter a value in Kbps to guarantee sufficient upload bandwidth for IPTV service.",
								"display": "INCLUDE_IPTV",
								"section": "s_bandwidth_control",
								"title": "Upstream Bandwidth Guarantee",
								"type": "name"
							},
							{
								"content": "Enter a value in Kbps to guarantee sufficient download bandwidth for IPTV service.",
								"display": "INCLUDE_IPTV",
								"section": "s_bandwidth_control",
								"title": "Downstream Bandwidth Guarantee",
								"type": "name"
							}
						],
						"content": "(Optional) Enable IPTV Bandwidth Guarantee.",
						"display": "INCLUDE_IPTV",
						"section": "s_bandwidth_control",
						"type": "paragraph"
					},
					"(Optional) Enable Telephony Bandwidth Guarantee to ensure sufficient bandwidth for Telephony service.",
					"Click Save."
				],
				"section": "s_bandwidth_control",
				"title": "To configure Bandwidth Control",
				"type": "step"
			},
			{
				"content": "Controlling Rules",
				"section": "s_bandwidth_rules",
				"type": "title"
			},
			{
				"content": "This table displays details of all controlling rules.",
				"section": "s_bandwidth_rules",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Enter a range of IP addresses to be controlled.",
					"Enter a range of port numbers to be controlled.",
					"Select the protocol type for this rule.",
					"Select a priority level for this rule. 1 is the highest priority level and 8 is the lowest priority level. The total upload and download bandwidth will be allocated to guarantee the minimal rate of all bandwidth control rules.",
					"Enter the minimum and maximum upload bandwidth (in Kbps) through the WAN port.",
					"Enter the minimum and maximum download bandwidth (in Kbps) through the WAN port.",
					"Select Enable This Entry.",
					"Click Save."
				],
				"section": "s_bandwidth_rules",
				"title": "To add a new rule",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"section": "s_bandwidth_rules",
				"type": "paragraph"
			}
		],
		"TITLE": "Bandwidth Control"
	},
	"udpxy": {
		"CONTENT": [
			{
				"content": "UDP proxy receives and transforms specific multicast packets into unicast packets, and sends them to clients via TCP connections.",
				"type": "paragraph"
			}
		],
		"TITLE": "UDP Proxy"
	},
	"upnp": {
		"CONTENT": [
			{
				"content": "By default, the UPnP (Universal Plug-and-Play) feature is enabled to allow devices, such as computers and Internet appliances, to automatically discover and communicate with each other on the local network.",
				"section": "s_upnp",
				"type": "paragraph"
			},
			{
				"content": "You may need to enable the UPnP if you want to use applications for multiplayer gaming, peer-to-peer connections, real-time communication (such as VoIP or teleVoIP conference) or remote assistance, etc.",
				"section": "s_upnp",
				"type": "paragraph"
			},
			{
				"content": [
					"When both are enabled, you can add automatic UPnP port forwarding rules for devices that are plugged into the LAN ports of the modem router, such as the IP camera and game console.",
					"When UPnP or UPnP Port Forwarding is disabled, UPnP port forwarding rules cannot be added for these devices."
				],
				"display": "INCLUDE_UPNP_PORTMAP_SWITCH",
				"section": "s_upnp",
				"title": "UPnP/UPnP Port Forwarding",
				"type": "step"
			},
			{
				"content": "The UPnP Service List displays the UPnP information of the local host(s).",
				"section": "s_upnp_service_list",
				"title": "UPnP Service List",
				"type": "name"
			}
		],
		"TITLE": "UPnP"
	},
	"usb3g": {
		"CONTENT": [
			{
				"content": "Select the checkbox to enable 3G/4G as the backup solution for Internet access.",
				"title": "Enable 3G/4G as a backup solution for Internet access",
				"type": "name"
			},
			{
				"content": "Displays whether or not a 3G/4G USB modem is plugged into the router.",
				"title": "3G/4G USB Modem",
				"type": "name"
			},
			{
				"content": "Displays the PIN status of the SIM card, including Unable to unlock SIM card, Ready, SIM Locked, PIN Locked, and Unknown Error.",
				"title": "PIN Status",
				"type": "name"
			},
			{
				"content": "Displays the ISP (Internet Service Provider) of the 3G or 4G network. You can select your mobile ISP after you enable 3G/4G as the backup solution for Internet access.",
				"title": "Mobile ISP",
				"type": "name"
			},
			{
				"content": "Select the checkbox to set the Dial Number, APN, Username and Password manually.",
				"title": "Set Dial Number, APN, Username and Password manually",
				"type": "name"
			},
			{
				"content": "Enter the Dial Number, APN, Username and Password provided by your ISP.",
				"title": "Dial Number/APN/Username/Password",
				"type": "name"
			},
			{
				"content": "Select an authentication type from the drop-down list. The default method is Auto. Some ISPs may require a specific authentication type, please confirm it with your ISP or keep the default settings.",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Displays whether or not the router is connected to the 3G or 4G network.",
				"title": "Connection Status",
				"type": "name"
			},
			{
				"content": "The following settings will only display if you enable 3G/4G as the backup solution for Internet access.",
				"type": "paragraph"
			},
			{
				"content": "< Advanced >",
				"type": "paragraph"
			},
			{
				"content": "The typical MTU (Maximum Transmission Unit) size for 3G or 4G network is 1480 Bytes.",
				"title": "MTU Size (in bytes)",
				"type": "name"
			},
			{
				"content": "Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.",
				"title": "Echo Request Interval",
				"type": "name"
			},
			{
				"content": "If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.",
				"title": "Use the IP Specified by ISP",
				"type": "name"
			},
			{
				"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the Primary DNS and Secondary DNS fields respectively. Otherwise disable this feature to obtain the DNS IP address(es) automatically.",
				"title": "Use the Following DNS Addresses",
				"type": "name"
			},
			{
				"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
				"display": "INCLUDE_ENABLE_PUBLIC_DNS",
				"title": "Use Public DNS Server when DNS disrupted",
				"type": "name"
			},
			{
				"content": "Click to configure the advanced settings of the 3G/4G USB modem by uploading the downloaded .bin file(s).",
				"title": "3G/4G USB Modem Settings",
				"type": "name"
			}
		],
		"TITLE": "3G/4G Settings"
	},
	"usb3gModemList": {
		"CONTENT": [
			{
				"content": "This table displays details of configured 3G/4G USB Modems.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Click Browse. Locate and select the downloaded .bin files.",
					"Click Upload."
				],
				"title": "To upload 3G/4G USB modem configuration files",
				"type": "step"
			}
		],
		"TITLE": "3G/4G USB Modem Settings"
	},
	"usbManage": {
		"CONTENT": [
			{
				"content": "This feature allows you to share USB storage devices among different clients in the local area network or through the Internet.",
				"type": "paragraph"
			},
			{
				"content": "Device Settings",
				"section": "s_device_settings",
				"type": "title"
			},
			{
				"content": "The Device Settings section displays the basic information of the USB storage device connected via the USB port. A USB flash disk usually has only one volume.",
				"section": "s_device_settings",
				"type": "paragraph"
			},
			{
				"content": "Note A gray area represents a volume that is disabled. You can click the area to share the specific volume.",
				"section": "s_device_settings",
				"type": "paragraph"
			},
			{
				"content": "Usually, the router automatically detects any newly attached device. If not, click this button to scan and refresh the screen with the updated information.",
				"section": "s_device_settings",
				"title": "Scan",
				"type": "name"
			},
			{
				"content": "Click this button to safely unmount the USB storage device before physically unplugging it from the USB port.<br><br>Note The Remove button only appears when the USB storage device is connected to the router. When the current volume is busy, you cannot remove the USB storage device.",
				"section": "s_device_settings",
				"title": "Remove",
				"type": "name"
			},
			{
				"content": [
					"Attach the USB storage device to the USB port directly or using a USB cable. If the device requires bundled external power, make sure the external power has been connected.",
					"The newly attached USB device should be automatically detected by the router and displayed the information under the <b>Device Settings</b> section. If not, click <b>Scan</b>."
				],
				"section": "s_device_settings",
				"title": "To set up a file server",
				"type": "step"
			},
			{
				"content": "Sharing Settings",
				"section": "s_sharing_settings",
				"type": "title"
			},
			{
				"content": "This function allows you to access the connected USB storage device with the Network/Media Server Name, namely, visiting \\\\Network/Media Server Name (for Windows) or smb//Network/Media Server Name (for Mac).",
				"section": "s_sharing_settings",
				"title": "Network/Media Server Name",
				"type": "name"
			},
			{
				"content": "Folder Sharing",
				"section": "s_folder_sharing",
				"type": "title"
			},
			{
				"content": "This function allows you to customize how to share content on the USB storage device.",
				"section": "s_folder_sharing",
				"type": "paragraph"
			},
			{
				"content": "Toggle On to share all the files and folders or Off to only share the selected folders.",
				"section": "s_folder_sharing",
				"title": "Share All",
				"type": "name"
			},
			{
				"content": "Toggle On to enable authentication which requires the users to enter a valid username and password to access all the shared folders.",
				"section": "s_folder_sharing",
				"title": "Enable Authentication",
				"type": "name"
			},
			{
				"content": [
					"Disable Share All and click Add.",
					"Select the folder to share in the Volume Name drop-down list.",
					"Click Browse and select the path to the folder to be shared.",
					"Specify a name for the folder as you like in the Folder Name field.",
					{
						"children": [
							{
								"content": "Enable Authentication Select the checkbox to enable authentication for this folder sharing, and you will be required to use a username and password to access the folder.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							},
							{
								"content": "Enable Write Access If you select this checkbox, network clients can modify this folder.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							},
							{
								"content": "Enable Media Sharing Select this checkbox to enable media sharing for this folder, and you can view photos, play music and watch movies stored in this folder directly from DLNA-supported devices.",
								"section": "s_folder_sharing",
								"type": "paragraph"
							}
						],
						"content": "Decide the way you share the folder",
						"section": "s_folder_sharing",
						"type": "paragraph"
					},
					"Click Save."
				],
				"section": "s_folder_sharing",
				"title": "To share a new folder",
				"type": "step"
			},
			{
				"content": "Note <br>1. The router can share eight volumes at most. You can click the bulb icon on the page to detach the corresponding volume you do not need to share. <br>2. For the comprehensive guide, please refer to the User Guide on the product's support page.",
				"section": "s_folder_sharing",
				"type": "paragraph"
			}
		],
		"TITLE": "USB Storage Device"
	},
	"virtualServer": {
		"CONTENT": [
			{
				"content": "Virtual Servers are used to set up public services on the local network. A virtual server is defined as an external port, and all requests from the Internet to this external port will be redirected to a designated computer, which must be configured with a static or reserved IP address. When you build up a server on the local network and want to share it on the Internet, Virtual Servers can realize the service and provide it to the Internet users.",
				"type": "paragraph"
			},
			{
				"content": "The table displays the relevant parameters of the virtual server.",
				"type": "paragraph"
			},
			{
				"content": "Displays the name of your virtual server.",
				"title": "Service Type",
				"type": "name"
			},
			{
				"content": "Displays the port number or a range of ports used by the virtual server.",
				"title": "External Port",
				"type": "name"
			},
			{
				"content": "Displays the IP address of the computer running the service application.",
				"title": "Internal IP",
				"type": "name"
			},
			{
				"content": "Displays the port number of computer running the service application.",
				"title": "Internal Port",
				"type": "name"
			},
			{
				"content": "Displays the protocol used for the service application TCP, UDP, or All (All protocols supported by the router).",
				"title": "Protocol",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "If you want to allow access only from specific IP addresses, select <b>Only These IP Addresses</b> and add them to the list. No more than 5 addresses can be added.",
						"display": "INCLUDE_IP_RESTRIC_FORWARD_VS",
						"title": "Only These IP Addresses",
						"type": "name"
					},
					{
						"content": "If you want to allow access from every IP address, select <b>Everyone</b>.",
						"display": "INCLUDE_IP_RESTRIC_FORWARD_VS",
						"title": "Everyone",
						"type": "name"
					}
				],
				"content": "Access Control is used to allow specific IP addresses (no more than 5) or every IP address to access the network. Select an access mode according to your needs.",
				"display": "INCLUDE_IP_RESTRIC_FORWARD_VS",
				"title": "Access Control",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Select an interface name from the drop-down list.",
					"Click View Existing Applications to select a service from the list to automatically populate the appropriate port number in the External Port and Internal Port fields. If the service is not listed, enter the External Port number (e.g. 21) or a range of ports (e.g. 21-25). Leave the Internal Port blank if it is the same as the External Port or enter a specific port number (e.g. 21) if the External Port is a single port.",
					"Enter the IP address of the computer running the service application in the Internal IP field.",
					"Select a protocol for the service application: TCP, UDP, or All from the Protocol drop-down list.",
					"Select Enable This Entry.",
					"Click Save."
				],
				"title": "To set up a Virtual Server rule",
				"type": "step"
			},
			{
				"content": "<strong>Note</strong><br>1.If you want to disable this entry, click the Bulb icon.<br>2.It is recommended to keep the default settings of Internal Port and Protocol if you are not clear about which port or protocol to use.<br>3.If the local host device is hosting more than one type of available services, you need to create a rule for each service. Please note that the External Port should NOT be overlapped.",
				"type": "paragraph"
			}
		],
		"TITLE": "Virtual Servers"
	},
	"virtualServerGame": {
		"CONTENT": [
			{
				"content": "Game Virtual Servers are used to set up public game services on the local network, making your game experience more stable and faster. A virtual server is defined as an external port, and all requests from the internet to this external port will be redirected to a designated client, which must be configured with a static or reserved IP address. When you build up a game server on the local network and want to share it on the internet, Virtual Servers can realize the service and provide it to the Internet users.",
				"type": "paragraph"
			},
			{
				"content": "The table displays the relevant parameters of the game virtual server.",
				"type": "paragraph"
			},
			{
				"content": "Displays the name of your game virtual server entry.",
				"title": "Game Name",
				"type": "name"
			},
			{
				"content": "Displays the platform of your virtual server entry.",
				"title": "Platform",
				"type": "name"
			},
			{
				"content": "Displays the port number or a range of ports used by the virtual server.",
				"title": "External Port",
				"type": "name"
			},
			{
				"content": "Displays the IP address of the client running the service application.",
				"title": "Internal IP",
				"type": "name"
			},
			{
				"content": "Displays the protocol used for the service application TCP, UDP, or All (All protocols supported by the router).",
				"title": "Protocol",
				"type": "name"
			},
			{
				"content": [
					"Click <b>Add</b>.",
					"Search for your desired game.",
					"If the game is included, select it and click <b>NEXT</b>, and select a WAN in <b>Interface Name</b>. In <b>Platform</b>, select the platform on which you will play the game. Click <b>View Connected Devices</b> to select the client you want to set the virtual server for.",
					"If the game is not included, click <b>Add a game manually</b>, and select a WAN in <b>Interface Name</b>. In <b>Game Name</b>, specify a name for this rule. Click <b>View Connected Devices</b> to select the client you want to set the virtual server for.",
					"In <b>External Port</b>, specify the port or port range exclusive for gaming (in the format of XX-XX or XX).",
					"Select a <b>Protocol</b> (TCP, UDP, or All) according to the real situation.",
					"Click <b>Enable This Entry</b>, and click <b>Save</b>."
				],
				"title": "To Create a Game Virtual Server Rule",
				"type": "step"
			},
			{
				"content": "<b>Note</b><br>1. If you want to disable this entry, click the Bulb icon.<br>2. If you added a game manually, please view the game’s official website for the port and protocol.<br>3. If the local host device is hosting more than one type of available service, you need to create a rule for each service. Please note that the External Port should NOT be overlapped.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game Virtual Servers"
	},
	"voice_advance": {
		"CONTENT": [
			{
				"content": "Telephone Numbers allows you to add telephone accounts and to modify their settings.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select your Telephony Provider from the drop-down list and then enter the parameters provided by your service provider. If your provider is not listed, select Other. The parameters differ according to your selection.",
					"Click Save."
				],
				"title": "To add a new telephone number",
				"type": "step"
			},
			{
				"content": "With the Anonymous Call function you can block transmission of your caller ID. Then when you call someone, their telephone display will show not your telephone number, but \"Unknown\" or something similar. ",
				"title": "Anonymous Call",
				"type": "name"
			},
			{
				"content": "Specify which information sends to your telephony provider when suppression of your caller ID (Anonymous Call) is enabled. The default setting CLIR via display name is usually correct. If problems with suppressing the caller ID arise, you can try out a different option.",
				"title": "Anonymous Call Type",
				"type": "name"
			},
			{
				"content": "Country/Area Code Setting",
				"display": "INCLUDE_VOIP_COUNTRY_AREA_CODE",
				"type": "title"
			},
			{
				"content": "When you dial a number written in the Exception, these numbers will not be added with country code and area code. The Exception supports filling in *, #, X, x, and digits. X or x represents any single digit.",
				"display": "INCLUDE_VOIP_COUNTRY_AREA_CODE",
				"title": "Exception",
				"type": "name"
			},
			{
				"content": "Advanced Settings",
				"type": "title"
			},
			{
				"content": "Select the interface of the SIP server to send and receive VoIP traffic. Select Any_WAN for over-the-Internet connection, or select LAN for over-the-local-network connection.",
				"title": "Bound Interface",
				"type": "name"
			},
			{
				"content": "Select your location. The router is embedded with the default location-based parameters such as ring tones. The default is Germany.",
				"title": "Locale Selection",
				"type": "name"
			},
			{
				"content": "DSCP (Differentiated Services Code Point) is the first 6 bits in the ToS (Tpye of Service) byte. DSCP marking allows you to ensure preferential treatment for higher-priority traffic on the network based on the DSCP value. Select DSCP for the SIP (Session Initiation Protocol) and RTP (Real-time Transport Protocol) respectively. If you are unsure, please keep the default value.",
				"title": "DSCP for SIP and for RTP",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this option to send DTMF tones in SIP INFO message to the remote end.",
						"title": "SIP INFO",
						"type": "name"
					},
					{
						"content": "Select this option to capture the entered number on the phone's keypad, then convert it into a digital form and send it to the other end; the receiver will generate the tone according to the digital form it receives. This option is recommended as it can still remain the accuracy of DTMF tone when the network traffic congestion occurs.",
						"title": "RFC2833",
						"type": "name"
					},
					{
						"content": "Select this option to send the DTMF tone as an audio when you tap the keypad on the phone.",
						"title": "In-band",
						"type": "name"
					}
				],
				"content": "Select one of the following protocols for DTMF relay setting. If you are unsure of which one to select, please keep the default value.",
				"title": "DTMF Relay Setting",
				"type": "name"
			},
			{
				"content": "Enter the expiration time of the SIP registration.",
				"title": "Registry Expiration Time",
				"type": "name"
			},
			{
				"content": "Enter the time duration for which the router sends a request to retry registering automatically prior to the Registry Expiration Time. If you are unsure, please keep the default value.",
				"title": "Registry Retry Interval",
				"type": "name"
			},
			{
				"content": "Enter the SIP keep-alive interval for which the router will sends a UDP packet(0x0b,0x0a) to the SIP server to keep the SIP transport connection alive. Value 0 means disable this feature. If you are unsure, please keep the default value.",
				"display": "typeof(INCLUDE_SIP_KEEPALIVE_UI) != 'undefined'",
				"title": "SIP Keep Alive Interval",
				"type": "name"
			},
			{
				"content": "Enter the duration for your phone to ring when a call comes in. When this duration is exceeded, the incoming call will be hung up.  This feature does not take effect when Voice Mail is turned on or Call Forwarding rule of busy condition is set .",
				"title": "No Answer Time",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable T.38 support that allows fax documents to be transferred in real-time between two standard Group 3 facsimile terminals over the Internet or other networks using IP protocols. This function is only effective between two T.38-enabled terminals.",
				"title": "T.38 Support",
				"type": "name"
			},
			{
				"content": "Select the checkbox to use the pound sign (#) as an end-of-dialing.",
				"title": "End with #",
				"type": "name"
			},
			{
				"content": "Select the display mode for Incoming Number. Expanded Mode will display the date, calling line and call party name, while the simple mode will display the date and calling line",
				"title": "Incoming Number Display",
				"type": "name"
			}
		],
		"TITLE": "Telephone Numbers"
	},
	"voice_basic": {
		"CONTENT": [
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'On this page, it allows you to add VoIP accounts and Telephone numbers and to modify their settings.':'Telephone Numbers allows you to add telephone accounts and to modify their settings.') + "",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select your Telephony Provider from the drop-down list and then enter the parameters provided by your service provider. If your provider is not listed, select Other. The parameters differ according to your selection.",
					"Click Save."
				],
				"title": "To add a new telephone account",
				"type": "step"
			},
			{
				"content": "With the Anonymous Call function you can block transmission of your caller ID. Then when you call someone, their telephone display will show not your telephone number, but \"Unknown\" or something similar.",
				"title": "Anonymous Call",
				"type": "name"
			},
			{
				"content": "Specify which information sends to your telephony provider when suppression of your caller ID (Anonymous Call) is enabled. The default setting CLIR via display name is usually correct. If problems with suppressing the caller ID arise, you can try out a different option.",
				"title": "Anonymous Call Type",
				"type": "name"
			}
		],
		"TITLE": "Telephone Numbers"
	},
	"voice_callblocks": {
		"CONTENT": [
			{
				"content": "DND (Do Not Disturb) allows you to temporarily block all incoming calls based on your specific schedule. The blocked calls will be recorded in the Call Log table. Call Blocking allows you to block unwanted calls and to prevent the router from making certain call types. The blocked calls will not be recorded in the Call Log table.",
				"type": "paragraph"
			},
			{
				"content": "DND (Do Not Disturb)",
				"type": "title"
			},
			{
				"content": [
					"Toggle On to enable DND.",
					"Specify the days you want to block the incoming calls.",
					"Set the start time and end time of the DND period you want to block incoming calls."
				],
				"title": "To configure DND",
				"type": "step"
			},
			{
				"content": "Call Blocking",
				"type": "title"
			},
			{
				"content": "The specified numbers listed under this list are blocked at all time.",
				"title": "Incoming Calls",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Select Specific Number and enter the telephone number that you want to block in the Number field, or Anonymous Number to block all unknown calls.",
					"Click Save."
				],
				"title": "To add a new entry",
				"type": "step"
			},
			{
				"content": "The specified call types and numbers listed under this list are not allowed to be called.",
				"title": "Outgoing Calls",
				"type": "name"
			},
			{
				"content": [
					"Click Add.",
					"Select a Call Type from the drop-down list that you want to block. If Call with Specific Number Prefix is selected, add a telephone number prefix in the Number Prefix field.",
					"Click Save."
				],
				"title": "To add a new entry",
				"type": "step"
			}
		],
		"TITLE": "DND & Call Blocking"
	},
	"voice_callforward": {
		"CONTENT": [
			{
				"content": "Call Forwarding allows you to redirect incoming calls to a designated phone number.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select a call type to be forwarded.<br><b>All Incoming Calls: </b>If this option is selected, all incoming calls will be forwarded.<br><b>Calls to the Telephone Number: </b>If this option is selected, select a telephone number from the list. Any incoming calls to this number will be forwarded.<br><b>Calls to the Phone: </b>If this option is selected, select a telephony device from the list. Any incoming calls to this device will be forwarded.<br><b>Calls from a Person in the Telephone Book: </b>If this option is selected, select a contact from the list. Any incoming calls from this contact will be forwarded.<br><b>Calls from the Telephone Number: </b>If this option is selected, enter a specific telephone number. Any incoming calls from this number will be forwarded.",
					"Enter a Destination Telephone Number that incoming calls will be redirected to.",
					"Select Forward the Calls via from the drop-down list.",
					"Select the Call Forward Condition: <br><b>Unconditional: </b>All incoming calls will be redirected to the designated telephone number whether the receiver is busy or not.<br><b>No Answer: </b>Incoming calls that are not answered for the specified time period will be redirected to the designated telephone number.<br><b>Busy:</b> When there is no phone can answer for the incoming call, incoming calls will be redirected to the designated telephone number.",
					"If Call Forward Condition is No Answer, you can fill in the <b>Waiting Time</b> to specify how long to wait before redirecting the incoming call.",
					"Click Save."
				],
				"display": "!window['INCLUDE_CALLFWD_SCHEDULE']",
				"title": "To add a new entry",
				"type": "step"
			},
			{
				"content": [
					"Click Add.",
					"Select a call type to be forwarded.<br><b>All Incoming Calls: </b>If this option is selected, all incoming calls will be forwarded.<br><b>Calls to the Telephone Number: </b>If this option is selected, select a telephone number from the list. Any incoming calls to this number will be forwarded.<br><b>Calls to the Phone: </b>If this option is selected, select a telephony device from the list. Any incoming calls to this device will be forwarded.<br><b>Calls from a Person in the Telephone Book: </b>If this option is selected, select a contact from the list. Any incoming calls from this contact will be forwarded.<br><b>Calls from the Telephone Number: </b>If this option is selected, enter a specific telephone number. Any incoming calls from this number will be forwarded.",
					"Enter a Destination Telephone Number that incoming calls will be redirected to.",
					"Select Forward the Calls via from the drop-down list.",
					"Select the Call Forward Condition: <br><b>Unconditional: </b>All incoming calls will be redirected to the designated telephone number whether the receiver is busy or not.<br><b>No Answer: </b>Incoming calls that are not answered for the specified time period will be redirected to the designated telephone number.<br><b>Busy:</b> When there is no phone can answer for the incoming call, incoming calls will be redirected to the designated telephone number.",
					"If Call Forward Condition is No Answer, you can fill in the <b>Waiting Time</b> to specify how long to wait before redirecting the incoming call.",
					"Select whether to enable Schedule Function. With Call Forwarding Schedule, you can enable the forwarding rules during a specific period. For example, between 09:00 am and 04:00 pm.",
					"Click Save."
				],
				"display": "window['INCLUDE_CALLFWD_SCHEDULE']",
				"title": "To add a new entry",
				"type": "step"
			},
			{
				"content": "Note If you want to disable this entry, click the Bulb icon.",
				"type": "paragraph"
			}
		],
		"TITLE": "Call Forwarding"
	},
	"voice_calllog": {
		"CONTENT": [
			{
				"content": "Call Log records the details of different types of calls through your router. Toggle On to enable Call Log.",
				"type": "paragraph"
			},
			{
				"content": [
					"When you select a certain type in the dropdown menu, the Call Log will only display the call logs of that type.<br><b>Incoming: </b>The incoming call successfully answered by you or was diverted to voicemail.<br><b>Outgoing: </b>The call made by you.<br><b>Forward: </b>The incoming call that was automatically  redirected to a different destination number.<br><b>Missed: </b>The incoming call that has rung on the your device, but was not answered before it stopped ringing and was not diverted to voicemail.<br><b>Rejected: </b>The incoming call that was blocked by DND(Do Not Disturb) or Call Blocking feature."
				],
				"title": "Type",
				"type": "step"
			},
			{
				"content": "When you click the plus sign on the call log, it will automatically jump to the Telephone Book and add the number to the Private Phone Number so that you can quickly add a telephone book entry.",
				"title": "Add to Telephone Book",
				"type": "name"
			}
		],
		"TITLE": "Call Log"
	},
	"voice_callthrough": {
		"CONTENT": [
			{
				"content": "Call Through allows you to place calls using the router even when you are not at home, which may help you lower your long-distance or international calling costs.",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On to enable Call Through.",
					"Select the number to be used to receive the call in Number for Incoming list.",
					"Select the number to be used to forward the call to the destination number in the Number for Outgoing list. You can also select Auto to let the router make the decision.",
					"Set a new PIN. It is a four-digit code to be entered every time you want to forward the call to the destination number. The default is 0000.",
					"You are recommended to enable Keep Only Accept Calls from the Numbers Below, and click Add More Numbers to add the numbers that are allowed to call through. Otherwise, all calls will be accepted.",
					"Click Save."
				],
				"title": "To configure Call Through",
				"type": "step"
			},
			{
				"content": [
					"When you are not at home, call the Number for Incoming you selected in step 2.",
					"Input the PIN when you hear the tone. Remember to end the PIN with a #.",
					"Dial the number you actually want to call."
				],
				"title": "Now you can follow the process below to call through",
				"type": "step"
			}
		],
		"TITLE": "Call Through"
	},
	"voice_dectadv": {
		"CONTENT": [
			{
				"content": "Toggle On to enable DECT and configure your DECT handsets.",
				"type": "paragraph"
			},
			{
				"content": "Registration",
				"type": "title"
			},
			{
				"content": "Use the default PIN or enter a new PIN to register your DECT handset. The default is 0000.",
				"type": "paragraph"
			},
			{
				"content": "Radio Field Strength",
				"type": "title"
			},
			{
				"children": [
					{
						"content": "Select the checkbox to enable this function which will decrease the base transmit power and shorten the DECT handset signal coverage.",
						"title": "Reduce DECT Field Strength",
						"type": "name"
					},
					{
						"content": "Select this option if all registered handsets support Eco mode. In this mode, all DECT bases and DECT handsets do not emit any signal when they are in standby for more than one minute.",
						"title": "Eco DECT",
						"type": "name"
					}
				],
				"content": "Change the radio field strength by configuring these 2 functions.",
				"type": "paragraph"
			},
			{
				"content": "Security",
				"type": "title"
			},
			{
				"content": "This option is enabled by default to make DECT/CAT-iq security effective. If disabled, CAT-iq handset will be unable to receive or place a phone call.",
				"type": "paragraph"
			}
		],
		"TITLE": "DECT Settings"
	},
	"voice_digitmap": {
		"CONTENT": [
			{
				"content": "A digit map can be used to match digits to control numbers from being dialed. A number can only be dialed out when the sequence of its digits matches the digit map.",
				"type": "paragraph"
			},
			{
				"content": [
					"Enter a digit map rule by referring to the example settings.",
					"Save the settings. Now, only the numbers matching the digit map can be dialed out."
				],
				"title": "To use the digit map",
				"type": "step"
			}
		],
		"TITLE": "Digit Map"
	},
	"voice_electionRule": {
		"CONTENT": [
			{
				"content": "Call Rules allows you to call different types of numbers using different outgoing numbers if you have more than one telephone account.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Select type of Outgoing Call Match from the drop-down list, including Mobilephone, International Call, Prefix Match and Exact Match. Mobilephone type will match all numbers that start with 015, 016 and 017.  International Call type will match all numbers that start with 00. Prefix Match type allows you to enter the prefix of numbers to be matched in Call Number Prefix. Exact Match type allows you to enter the whole number to be matched in Call Number.",
					"If you slect Prefix Match, when your dialing number starts with Call Number Prefix, this rule will take effect. If you select Exact Match, only when your dialing number is same as Call Number, this rule will take effect. If the Call Number Prefix and the Call Number are the same when you have Prefix Match rule and Exact Match rule at the same time, the Exact Match rule will take precedence.",
					"Select a Number for Outgoing Calls from the drop-down list. If the dialing number matches the defined call type, number prefix or whole number, the outgoing call will be made using the number you specified.",
					"Click Save."
				],
				"title": "To add a new rule",
				"type": "step"
			}
		],
		"TITLE": "Call Rules"
	},
	"voice_telebook": {
		"CONTENT": [
			{
				"content": "There are two functions on this page, Telephone Book and Emergency Number. Telephone Book allows you to save contact details and assign a speed dial number to the contact.  Emergency Number helps to make a call for help when emergency occurs.",
				"type": "paragraph"
			},
			{
				"content": "Telephone Book",
				"type": "title"
			},
			{
				"content": "This table displays details of all contacts.",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					"Enter the Last Name and First Name of your contact.",
					"Enter the Private Phone Number, Work Phone Number, and Mobile Phone Number.",
					"Select the Speed Dial Number Type and enter the Speed Dial Number (between 01 and 99) or enter **7 before entering the Speed Dial Number if you want to assign one to this contact. This function allows you to quickly place a call with fewer numbers to dial. Simply press the speed dial number you entered followed by # to place a call.",
					"Click Save."
				],
				"title": "To add a new contact",
				"type": "step"
			},
			{
				"content": "Emergency Number Settings",
				"type": "title"
			},
			{
				"content": "Toggle On to enable Emergency Number which allows your telephony device to call a specific contact when the handset is picked up but no operation is done within a specific time period.",
				"title": "Emergency Number",
				"type": "name"
			},
			{
				"content": "Select a time period from the drop-down list to specify the time period before the phone makes the call automatically.",
				"title": "No Operation Time",
				"type": "name"
			},
			{
				"content": "Enter up to 5 telephone numbers for emergency calls. The phone will call these numbers in order if the previous call is not answered.",
				"title": "Emergency Number 1/2/3/4/5",
				"type": "name"
			}
		],
		"TITLE": "Telephone Book"
	},
	"voice_telephony": {
		"CONTENT": [
			{
				"content": "Telephony Devices allows you to configure phone settings for all registered devices.",
				"type": "paragraph"
			},
			{
				"content": "Displays the assigned number of your telephony device to receive incoming calls through your router.",
				"title": "Number for Incoming Calls",
				"type": "name"
			},
			{
				"content": "Displays the number used to make calls between telephony devices that are connected to the router. This number is fixed and cannot be changed.",
				"title": "Internal Number",
				"type": "name"
			},
			{
				"content": "Displays the number used by your telephony devices to make outgoing calls through your router. The default is Auto, which means the router will select an available number to be the outgoing number.",
				"title": "Number for Outgoing Calls",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable fax mode.When fax mode is enabled, the codec used for outgoing calls on the device supports only G.711. For incoming calls, all the codecs supported by the device will used for negotiation. When fax mode is disable, both incoming and outgoing calls will use all the codecs supported by the device.",
				"display": "('INCLUDE_CODEC_ACCORDING_ENDPT') in window && ('INCLUDE_FAX_MODE') in window && INCLUDE_CODEC_ACCORDING_ENDPT === 1 && INCLUDE_FAX_MODE === 1",
				"title": "Fax Mode",
				"type": "name"
			},
			{
				"content": [
					"Click the Edit Icon that corresponds to the device you wish to modify.",
					"Edit the Device Name.",
					"Select the Number for Outgoing Calls from the drop-down list.",
					"Select the Number for Incoming Calls.",
					"Select the VAD Support checkbox to enable this function. VAD (Voice Activity Detection) saves bandwidth consumption by avoiding transmission of silence packets. It also ensures that the bandwidth is reserved only when voice activity is activated. It is enabled by default.",
					"Adjust the Speaker Gain slider to control the speaker sound.",
					"Adjust the Mic Gain slider to control the sound of the microphone.",
					"Click Save."
				],
				"display": "INCLUDE_DECT",
				"title": "To modify a telephony device",
				"type": "step"
			},
			{
				"content": [
					"Click the Edit Icon that corresponds to the device you wish to modify.",
					"Select the Number for Outgoing Calls from the drop-down list.",
					"Select the Number for Incoming Calls.",
					"Select the VAD Support checkbox to enable this function. VAD (Voice Activity Detection) saves bandwidth consumption by avoiding transmission of silence packets. It also ensures that the bandwidth is reserved only when voice activity is activated. It is enabled by default.",
					"Adjust the Speaker Gain slider to control the speaker sound.",
					"Adjust the Mic Gain slider to control the sound of the microphone.",
					"Click Save."
				],
				"display": "!INCLUDE_DECT",
				"title": "To modify a telephony device",
				"type": "step"
			},
			{
				"content": "Click to register a new DECT handset by following the on-screen instructions. For more details,please refer to the Application Guide on " + ($.getBrandConfig('name')) + " official website <a target=\"_blank\" href=\"http://" + ($.getBrandConfig('url')) + "\">http://" + ($.getBrandConfig('url')) + "</a>.",
				"display": "INCLUDE_DECT",
				"title": "> Register New DECT Handset",
				"type": "name"
			}
		],
		"TITLE": "Telephony Devices"
	},
	"voice_usbmail": {
		"CONTENT": [
			{
				"content": "Voice Mail allows callers to leave voice messages on the router's flash memory or a USB storage device with the appropriate configuration files when calls are not answered.",
				"display": "'INCLUDE_FLASH_VOICEMAIL' in window && INCLUDE_FLASH_VOICEMAIL === 1",
				"type": "paragraph"
			},
			{
				"content": "Voice Mail allows callers to leave voice messages on an external USB storage device with the appropriate configuration files when calls are not answered. To use this function, plug the USB storage device into the USB port on the router.",
				"display": "!('INCLUDE_FLASH_VOICEMAIL' in window) || !INCLUDE_FLASH_VOICEMAIL",
				"type": "paragraph"
			},
			{
				"content": "Voice Mail Settings",
				"type": "title"
			},
			{
				"content": [
					"Toggle On to enable Voice Mail.",
					"Enter the duration in the Waiting Time field for the incoming calls to go to voicemail when there is no response. This feature does not take effect when Call Forwarding rule of busy condition is set.",
					"Select the Greeting for Voice mail to use either the default or your custom greeting for the voice mail. You can click the Play icon to play the greeting.<br><strong>Note</strong>: Pick up the phone (analog phone or DECT handset) and dial *30 to record a personalized greeting for your voice mail.",
					"Enter a value in seconds in the Voice Mail Duration field to limit the length of each voice mail.",
					"(Optional) If you want to listen to your voice mails remotely, toggle On to enable Remote Access to Voice Mail and create a PIN in the Remote Access PIN field.<br><strong>Note</strong>: To access your voice mail remotely, dial the number for incoming calls. When your personal greeting starts, press *. Enter your Remote Access PIN when prompted.",
					"(Optional) If you want to get notified by e-mail when a new voice mail is received, enable Push Notification via E-mail for Voice Mails.",
					"Click Save."
				],
				"title": "To configure Voice Mail",
				"type": "step"
			},
			{
				"content": "Voice Mail List",
				"type": "title"
			},
			{
				"content": "This table displays details of all recorded voice mails.",
				"type": "paragraph"
			}
		],
		"TITLE": "Voice Mail"
	},
	"voice_usbmailBasic": {
		"CONTENT": [
			{
				"content": "Voice Mail allows callers to leave voice messages when calls are not answered. You can listen to your voicemails whenever you want.",
				"display": "'INCLUDE_FLASH_VOICEMAIL' in window && INCLUDE_FLASH_VOICEMAIL === 1",
				"type": "paragraph"
			},
			{
				"content": "Voice Mail allows callers to leave voice messages on an external USB hard drive or a USB flash disk with the appropriate configuration files when calls are not answered. To use this function, plug the USB hard drive or a USB flash disk into the USB port on the router.",
				"display": "!('INCLUDE_FLASH_VOICEMAIL' in window) || !INCLUDE_FLASH_VOICEMAIL",
				"type": "paragraph"
			},
			{
				"content": "Voice Mail Settings",
				"type": "title"
			},
			{
				"content": "Toggle On to enable Voice Mail. By default, this function is disabled.",
				"title": "Voice Mail",
				"type": "name"
			},
			{
				"content": "Voice Mail List",
				"type": "title"
			},
			{
				"content": "This table displays details of all received voice mails.",
				"type": "paragraph"
			}
		],
		"TITLE": "Voice Mail"
	},
	"voice_voiceapp": {
		"CONTENT": [
			{
				"content": "tpPhone allows registered mobile devices (phones or tablets) to make VoIP calls via the router's network.",
				"type": "paragraph"
			},
			{
				"content": "To register your mobile device, you need to configure the router and the tpPhone app.",
				"type": "paragraph"
			},
			{
				"content": [
					"Toggle On to enable tpPhone.",
					"Use the default PIN (0000) or enter a new PIN in the PIN field. It should be entered on the tpPhone app during registration.",
					"Click Save."
				],
				"title": "To configure the router",
				"type": "step"
			},
			{
				"content": "Registration",
				"type": "title"
			},
			{
				"content": "Your tpPhone must be registered on the product for you to make calls. For registration, a PIN is required. Define the PIN here (create a new one or keep the default 0000) and enter it on the tpPhone during registration.",
				"type": "paragraph"
			}
		],
		"TITLE": "tpPhone"
	},
	"voice_volte_on_modem": {
		"CONTENT": [
			{
				"content": "VoLTE (Voice over LTE) allows you to make phone calls over a 4G LTE network. Toggle on VoLTE to enable this feature. If VoLTE is disabled or unsupported, the router uses CSFB (Circuit Switched FallBack) to fall back to the 3G network for telephony service.Note To use this feature, your carrier must also support VoLTE calls. If you are not sure about it, contact your carrier for help.",
				"type": "paragraph"
			}
		],
		"TITLE": "VoLTE"
	},
	"vpnClient": {
		"CONTENT": [
			{
				"content": "The VPN Client feature allows you to connect selected clients on the local area network (LAN) to a remote VPN server via a VPN (Virtual Private Network). To use the VPN Client feature, you need to confirm the VPN connection type (such as OpenVPN, PPTP, etc.) with your VPN service provider, then create a VPN connection and select the LAN clients that will have access to the remote VPN server.",
				"section": "s_vpnClient",
				"type": "paragraph"
			},
			{
				"content": "Specify a name to distinguish different VPN servers.",
				"section": "s_vpnClient",
				"title": "Description",
				"type": "name"
			},
			{
				"content": "Select the service type for the VPN server.",
				"section": "s_vpnClient",
				"title": "VPN Type",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Enter the username provided by the OpenVPN server.",
						"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
						"section": "s_openvpnClient",
						"title": "Username(Optional)",
						"type": "name"
					},
					{
						"content": "Enter the password provided by the OpenVPN server.",
						"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
						"section": "s_openvpnClient",
						"title": "Password(Optional)",
						"type": "name"
					},
					{
						"content": "Click Browse to import the .ovpn file provided by the OpenVPN server, and wait for the progress bar to complete.",
						"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
						"section": "s_openvpnClient",
						"title": "Import .ovpn File",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Import CA Certificate File.",
								"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
								"section": "s_openvpnClient",
								"title": "Import CA File",
								"type": "name"
							},
							{
								"content": "Configure the .ovpn file manually.",
								"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
								"section": "s_openvpnClient",
								"title": "Manual Settings",
								"type": "name"
							}
						],
						"content": "If necessary, you can import the CA file or edit the .ovpn file manually.",
						"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
						"section": "s_openvpnClient",
						"title": "Import the CA file or edit the .ovpn file manually",
						"type": "name"
					}
				],
				"content": "Select the OpenVPN protocol to connect to the VPN server.",
				"display": "INCLUDE_VPN_CLIENT_OPENVPN == 1",
				"section": "s_openvpnClient",
				"title": "OpenVPN",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "The VPN server address can be provided as either a domain name or an IP address (for example: 218.18.1.73).",
						"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
						"section": "s_pptpvpnClient",
						"title": "VPN Server",
						"type": "name"
					},
					{
						"content": "The PPTP authentication username provided by the VPN server provider.",
						"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
						"section": "s_pptpvpnClient",
						"title": "Username",
						"type": "name"
					},
					{
						"content": "The PPTP authentication password provided by the VPN server provider, paired with the username.",
						"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
						"section": "s_pptpvpnClient",
						"title": "Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Automatically selects the optimal encryption.",
								"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
								"section": "s_pptpvpnClient",
								"title": "Auto",
								"type": "name"
							},
							{
								"content": "Maximum level for encryption.",
								"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
								"section": "s_pptpvpnClient",
								"title": "Max(MPPE)",
								"type": "name"
							},
							{
								"content": "No encryption. It is not recommended due to security risks.",
								"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
								"section": "s_pptpvpnClient",
								"title": "None",
								"type": "name"
							}
						],
						"content": "Select the encryption type supported by the VPN server.",
						"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
						"section": "s_pptpvpnClient",
						"title": "Encryption",
						"type": "name"
					}
				],
				"content": "Select the PPTP protocol to connect to the VPN server.",
				"display": "INCLUDE_VPN_CLIENT_PPTP == 1",
				"section": "s_pptpvpnClient",
				"title": "PPTP",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Import the WireGuard config file, and you can edit the .conf file manually.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Import WireGuard File",
						"type": "name"
					},
					{
						"content": "The information of the local network interface.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Interface",
						"type": "name"
					},
					{
						"content": "The private key validates the uniqueness of the interface.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Private Key",
						"type": "name"
					},
					{
						"content": "The tunnel IP/subnet.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Address",
						"type": "name"
					},
					{
						"content": "The information of the peer network interface.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Peer",
						"type": "name"
					},
					{
						"content": "The public key used by the local interface and the peer.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Public Key",
						"type": "name"
					},
					{
						"content": "The source IPs within the data packets can be transmitted.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Allowed IPs",
						"type": "name"
					},
					{
						"content": "The WireGuard VPN server IP.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Endpoint Address",
						"type": "name"
					},
					{
						"content": "The WireGuard VPN server port.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Endpoint Port",
						"type": "name"
					},
					{
						"content": "The time interval to ensure the VPN connection.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "Persistent Keepalive",
						"type": "name"
					},
					{
						"content": "Enter the DNS server.",
						"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
						"section": "s_openvpnClient",
						"title": "DNS Server",
						"type": "name"
					}
				],
				"content": "Select the WireGuard VPN protocol to connect to the VPN server.",
				"display": "INCLUDE_VPN_CLIENT_WIREGUARD == 1",
				"section": "s_openvpnClient",
				"title": "WireGuard",
				"type": "name"
			},
			{
				"content": "Enable this entry to connect to the VPN server.",
				"section": "s_vpnClient",
				"title": "Enable This Entry",
				"type": "name"
			},
			{
				"content": "Add clients that need to communicate over the VPN tunnel to allow those specified clients to access the VPN server.",
				"section": "s_vpnClient",
				"title": "Device List",
				"type": "name"
			}
		],
		"TITLE": "VPN Client"
	},
	"vpnStatus": {
		"CONTENT": [
			{
				"content": "This page displays the current status of VPN clients connected to the various VPN servers hosted on this router.\nOpenVPN, PPTP  VPN & IPSec VPN: Shows the list of clients for each service.\nWireGuard: Displays the pre-configured peer accounts for the WireGuard server.",
				"section": "s_vpn_connections",
				"type": "paragraph"
			}
		],
		"TITLE": "VPN Connections"
	},
	"wan": {
		"CONTENT": [
			{
				"content": "This table displays details of all the Internet connections you have set up. You can modify settings in an existing connection or add a new connection on this page.",
				"type": "paragraph"
			},
			{
				"content": "Click Add and configure the corresponding parameters.",
				"title": "To add an Internet connection",
				"type": "name"
			},
			{
				"content": "Select the modulation type of your DSL connection.",
				"display": "INCLUDE_VDSLWAN",
				"title": "DSL Modulation Type",
				"type": "name"
			},
			{
				"content": "Enter the VPI assigned by your ISP to specify the virtual path between endpoints in an ATM network.",
				"display": "INCLUDE_ADSLWAN",
				"title": "VPI",
				"type": "name"
			},
			{
				"content": "Enter the VCI assigned by your ISP to specify the virtual channel endpoints in an ATM network.",
				"display": "INCLUDE_ADSLWAN",
				"title": "VCI",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "<br><br>Select the Internet Connection Type and enter the corresponding parameters.",
				"type": "paragraph"
			},
			{
				"content": "Internet Connection Type Static IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a specific (fixed) IP address, subnet mask, gateway, and DNS parameters by your ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP and select a WAN Interface from the Default Gateway drop-down list as the IPv4 default gateway.",
				"title": "IP Address/Subnet Mask/Gateway/Primary DNS/Secondary DNS/Default Gateway",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Enter the information provided by your ISP and select a WAN Interface from the Default Gateway drop-down list as the IPv6 default gateway.",
				"title": "IPv6 Address/Prefix Length/IPv6 Gateway/Primary IPv6 DNS/Secondary IPv6 DNS/IPv6 Default Gateway",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Dynamic IP",
				"type": "title"
			},
			{
				"content": "Select this type if you are provided with a DHCP server connection by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCP server from your ISP.",
				"title": "IP Address/Subnet Mask/Gateway/Default Gateway",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "These parameters are automatically assigned by the DHCPv6 server from the ISP.",
				"title": "IPv6 Address/Prefix Length/IPv6 Gateway",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"content": "Select a WAN Interface from the drop-down list as the IPv6 default gateway.",
				"title": "IPv6 Default Gateway",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The default and typical MTU (Maximum Transmission Unit) size for most Ethernet networks is <b>1500 Bytes</b>. It is not recommended to change the default MTU size unless required by the ISP.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "Select this checkbox if your ISP's DHCP server does not support broadcast applications and you cannot get the IP address dynamically.",
						"title": "Get IP Using Unicast DHCP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Address",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					},
					{
						"content": "Enter a value into this field to specify the host name of the router.",
						"title": "Host Name",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type PPPoE",
				"type": "title"
			},
			{
				"content": "Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername",
				"title": "Enable Internet Domain",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"title": "Username/Password/Confirm Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"title": "On Demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).",
						"title": "Manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "If Auto (default), the router automatically determines the authentication type used by the ISP.",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.",
						"title": "PAP",
						"type": "name"
					},
					{
						"content": "If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.",
						"title": "CHAP",
						"type": "name"
					},
					{
						"content": "If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.",
						"title": "MS-CHAP",
						"type": "name"
					}
				],
				"content": "Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable IPv4.",
				"title": "IPv4",
				"type": "name"
			},
			{
				"content": "Select a WAN Interface from the drop-down list as the IPv4 default gateway.",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "IPv6 (Internet Protocol version 6) is the most recent version of the IP (Internet Protocol) and deals with the problem of IPv4 (Internet Protocol version 4) address exhaustion.If your ISP provides you with IPv6 service, select the checkbox to enable this feature.",
				"title": "IPv6",
				"type": "name"
			},
			{
				"content": "Select an addressing type to decide how to get an IPv6 address. Select <b>DHCPv6</b> to get a non-temporary IPv6 address or <b>SLAAC</b> to get an IPv6 address generated from the router advertisement packet according to the ISP. " + (window['INCLUDE_IPV6_PASSTHROUGH']? 'Select <b>Passthrough</b> to build a bridge only for IPv6 packets, which can be directly forwarded across the LAN and WAN interfaces.' : '') + " " + (window['INCLUDE_IPV6_NON_ADDRESS']? 'Select <b>Non-address</b> to obtain an IPv6 prefix for LAN devices without requiring an IP address on the WAN.' : '') + "",
				"title": "Addressing Type",
				"type": "name"
			},
			{
				"content": "Select a WAN Interface from the drop-down list as the IPv6 default gateway.",
				"title": "IPv6 Default Gateway",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this tunneling mechanism if your ISP uses DS-Lite deployment for assigning address.",
						"title": "DS-Lite",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The IPv4 mask length of the selected WAN connection.",
								"title": "IPv4 Mask Length",
								"type": "name"
							},
							{
								"content": "The prefix of the 6rd tunnel.",
								"title": "6rd Prefix",
								"type": "name"
							},
							{
								"content": "The length of the 6rd prefix.",
								"title": "6rd Prefix Length",
								"type": "name"
							},
							{
								"content": "The IPv4 address of the 6rd Border Relay for a given 6rd domain, which is used to send packets to a Border Relay in order to reach IPv6 destinations outside of the 6rd domain.",
								"title": "Border Relay IPv4 Address",
								"type": "name"
							}
						],
						"content": "Select this tunneling mechanism if your ISP uses 6rd deployment for assigning address.",
						"title": "6rd",
						"type": "name"
					},
					{
						"content": "Select this tunneling mechanism if your ISP uses 6to4 deployment for assigning address.",
						"title": "6to4",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Specify the IPv6 prefix (length) of the MAP Border Relay (BR).",
								"title": "BRIPv6Prefix (Len)",
								"type": "name"
							},
							{
								"content": "Specify the Port Set Identifier (Offset/Length), which is exclusively assigned to a MAP Customer Edge (CE).",
								"title": "PSID (Offset/Length)",
								"type": "name"
							},
							{
								"content": "Specify the Basic Mapping Rule (BMR) , which is used to calculate the IPv4 address, Port-Set, and IPv6 address of the MAP CE.",
								"title": "BMR",
								"type": "name"
							},
							{
								"content": "Specify the Forwarding Mapping Rule (FMR), which is used to implement direct communication between MAP-CE packets in the mesh network without the need for MAP-BR transit.",
								"title": "FMR",
								"type": "name"
							}
						],
						"content": "Select the type of Mapping of Address and Port (MAP): using Translation (T) or using Encapsulation (E).",
						"title": "MAP-T/MAP-E",
						"type": "name"
					}
				],
				"content": "IPv6 Tunnel is a transition mechanism that enables IPv6-only hosts to reach IPv4 services or vice versa and allows isolated IPv6 hosts and networks to reach each other over IPv4-only infrastructure before IPv6 completely supplants IPv4. It is a temporary solution for networks that do not support native dual-stack, where both IPv6 and IPv4 run independently. Select one of the mechanisms below for IPv6 Tunneling. Select <b>Auto</b> to obtain the IPv6 information automatically or <b>Manual</b> to enter the information provided by your ISP.",
				"title": "IPv6 Tunnel",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "By default, the Service Name and Access Concentrator (AC) Name are left blank. These fields should not be configured unless required by the ISP.",
						"title": "Service Name/Access Concentrator Name",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.",
								"type": "paragraph"
							}
						],
						"content": "The typical MTU (Maximum Transmission Unit) size for Ethernet networks is " + (window['INCLUDE_TTNET']? '1492' : '1480') + " Bytes.",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "It is a type of NAT. If Full-cone NAT is not enabled, the default NAT function will be used.",
						"title": "Full-cone NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.",
						"title": "Use the IP specified by ISP",
						"type": "name"
					},
					{
						"content": "Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.",
						"title": "Echo Request Interval",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following DNS Address",
						"type": "name"
					},
					{
						"content": "Select this checkbox and enter the IP address and gateway provided by your ISP.",
						"title": "Use IPv6 Specified by ISP",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following IPv6 DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"title": "Use the Following IPv6 DNS Address",
						"type": "name"
					},
					{
						"content": "When the DNS server provided by your ISP is unresponsive, the device will automatically switch to the public server on the Internet for name resolution.",
						"display": "INCLUDE_ENABLE_PUBLIC_DNS",
						"title": "Use Public DNS Server when DNS disrupted",
						"type": "name"
					}
				],
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type PPPoA",
				"display": "INCLUDE_ADSLWAN",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select this type if your Internet Service is enabled by telephone line (xDSL) and provided with a username and password by the ISP .':'Select this type if you use DSL (Digital Subscriber Line) service and are provided with a username and password by the ISP .') + "",
				"display": "INCLUDE_ADSLWAN",
				"type": "paragraph"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Username/Password/Confirm Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "In this mode, the Internet connection reconnects automatically any time it gets disconnected.",
						"display": "INCLUDE_ADSLWAN",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection will be terminated automatically after a specified time of inactivity (Max Idle Time) has elapsed. The connection is re-established when you attempt to access the Internet again.",
						"display": "INCLUDE_ADSLWAN",
						"title": "On Demand",
						"type": "name"
					},
					{
						"content": "In this mode, the Internet connection is controlled manually by clicking the Connect or Disconnect button in the table. This mode also supports the Max Idle Time function. Enter a maximum time (in minutes) the Internet connection can be inactive before it is terminated into the Max Idle Time field. The default value is 15 minutes. If you want the Internet connection to remain active at all time, enter 0 (zero).",
						"display": "INCLUDE_ADSLWAN",
						"title": "Manually",
						"type": "name"
					}
				],
				"content": "Select an appropriate connection mode that determines how to connect to the Internet.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Connection Mode",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "If Auto (default), the router automatically determines the authentication type used by the ISP.",
						"display": "INCLUDE_ADSLWAN",
						"title": "Auto",
						"type": "name"
					},
					{
						"content": "If PAP (Password Authentication Protocol), the router authenticates with the peer using two handshakes. Select this option if the ISP requires this authentication type.",
						"display": "INCLUDE_ADSLWAN",
						"title": "PAP",
						"type": "name"
					},
					{
						"content": "If CHAP (Challenge Handshake Authentication Protocol), the router authenticates with the peer using three handshakes and validates the peer's identify periodically. Select this option if the ISP requires this authentication type.",
						"display": "INCLUDE_ADSLWAN",
						"title": "CHAP",
						"type": "name"
					},
					{
						"content": "If MS-CHAP (Microsoft-Challenge Handshake Authentication Protocol), the router authenticates with the peer by piggybacking a peer challenge on the Response packet and an authenticator response on the Success packet. Select this option if the ISP requires this authentication type.",
						"display": "INCLUDE_ADSLWAN",
						"title": "MS-CHAP",
						"type": "name"
					}
				],
				"content": "Select an authentication type. The default is Auto. Some ISPs require a specific authentication type, please confirm it with the ISP or keep the default settings.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "Select a WAN Interface from the drop-down list as the IPv4 default gateway.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"display": "INCLUDE_ADSLWAN",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"children": [
							{
								"content": "<b>Note</b> In a rare case, your ISP may require you to adjust the MTU size for better network performance. You should not change the value unless it is absolutely necessary.",
								"display": "INCLUDE_ADSLWAN",
								"type": "paragraph"
							}
						],
						"content": "The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.",
						"display": "INCLUDE_ADSLWAN",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"display": "INCLUDE_ADSLWAN",
						"title": "IGMP Proxy",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) IP addresses, enable Use the IP Specified by ISP and enter the address into the ISP Specified IP Address field.",
						"display": "INCLUDE_ADSLWAN",
						"title": "Use the IP specified by ISP",
						"type": "name"
					},
					{
						"content": "Enter a time interval value between 0 and 120 (in seconds) for which the router requests Access Concentrator to echo at every interval. The default value is 30. 0 means no detection.",
						"display": "INCLUDE_ADSLWAN",
						"title": "Echo Request Interval",
						"type": "name"
					},
					{
						"content": "If the ISP provides the specific (fixed) DNS IP addresses, enable Use the Following DNS Addresses and enter the address(es) into the primary DNS and secondary DNS fields respectively. Otherwise disable this feature to obtain the server-assigned DNS IP address(es) automatically.",
						"display": "INCLUDE_ADSLWAN",
						"title": "Use the Following DNS Addresses",
						"type": "name"
					}
				],
				"display": "INCLUDE_ADSLWAN",
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type IPoA",
				"display": "INCLUDE_ADSLWAN",
				"type": "title"
			},
			{
				"content": "Select this type if your ISP provides an IPoA connection.",
				"display": "INCLUDE_ADSLWAN",
				"type": "paragraph"
			},
			{
				"content": "Enter the IP address and subnet mask provided by the ISP.",
				"display": "INCLUDE_ADSLWAN",
				"title": "IP Address/Subnet Mask",
				"type": "name"
			},
			{
				"content": "Enter your preferred gateway and DNS server.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Gateway/Primary DNS/Secondary DNS Server",
				"type": "name"
			},
			{
				"content": "Select a WAN Interface from the drop-down list as the IPv4 default gateway.",
				"display": "INCLUDE_ADSLWAN",
				"title": "Default Gateway",
				"type": "name"
			},
			{
				"content": "Click <b>Advanced</b> to view more advanced settings.",
				"display": "INCLUDE_ADSLWAN",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": "The typical MTU (Maximum Transmission Unit) size for Ethernet networks is 1480 Bytes.",
						"display": "INCLUDE_ADSLWAN",
						"title": "MTU Size",
						"type": "name"
					},
					{
						"content": "This feature is enabled by default. It's recommended to keep the default setting. If you disable it, you may have no access to the Internet.",
						"display": "INCLUDE_ADSLWAN",
						"title": "NAT",
						"type": "name"
					},
					{
						"content": "IGMP (Internet Group Management Protocol) is used to manage multicasting on TCP/IP networks. Some ISPs use IGMP to perform remote configuration on a router. It is enabled by default.",
						"display": "INCLUDE_ADSLWAN",
						"title": "IGMP Proxy",
						"type": "name"
					}
				],
				"display": "INCLUDE_ADSLWAN",
				"title": "Advanced",
				"type": "name"
			},
			{
				"content": "Internet Connection Type Bridge",
				"type": "title"
			},
			{
				"content": "Select this type if the ISP uses Bridge network deployment. No configuration is required for this type of connection.",
				"type": "paragraph"
			},
			{
				"content": "MAC Clone",
				"type": "title"
			},
			{
				"content": "Select the appropriate MAC Clone method as you need.",
				"type": "paragraph"
			},
			{
				"content": "Do NOT change the default MAC address of the router, in case the ISP does not bind the assigned IP address to the MAC address.",
				"title": "Do NOT Clone MAC Address",
				"type": "name"
			},
			{
				"content": "Select to copy the current MAC address of the computer that is connected to the router, in case the ISP binds the assigned IP address to the computer's MAC address.",
				"title": "Clone Current Computer MAC Address",
				"type": "name"
			},
			{
				"content": "Enter the MAC address manually, in case the ISP binds the assigned IP address to the specific MAC address.",
				"title": "Use Custom MAC Address",
				"type": "name"
			},
			{
				"content": "Interface Binding",
				"type": "title"
			},
			{
				"content": "Choose LAN ports, WiFi networks (SSID) and local services to bind to this WAN connection. Chosen local services or devices connected to these chosen interfaces will only access network through this WAN connection.",
				"type": "paragraph"
			}
		],
		"TITLE": "Internet Connections"
	},
	"wanBasicDSL": {
		"CONTENT": [
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'You can set up a new Internet connection on this page.':'You can set up a new Internet connection on this page.') + "",
				"type": "paragraph"
			},
			{
				"content": "It is enabled by default. You can disable it to prohibit Internet access.",
				"display": "INCLUDE_LTEWAN",
				"title": "Mobile Data",
				"type": "name"
			},
			{
				"content": "The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.",
				"display": "INCLUDE_LTEWAN",
				"title": "Network Mode",
				"type": "name"
			},
			{
				"content": "The name of the profile you've selected.",
				"display": "INCLUDE_LTEWAN",
				"title": "Profile Name",
				"type": "name"
			},
			{
				"content": "Select the type of your PDP (Packet Data Protocol).",
				"display": "INCLUDE_LTEWAN",
				"title": "PDP Type",
				"type": "name"
			},
			{
				"content": "Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "APN",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "<br><br>Select the Internet Connection Type and enter the corresponding parameters.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "DSL",
				"type": "title"
			},
			{
				"content": "Select your ISP (Internet Service Provider) from the drop-down list.",
				"title": "ISP List",
				"type": "name"
			},
			{
				"content": "Select the modulation type used for your DSL connection.",
				"title": "DSL Modulation Type",
				"type": "name"
			},
			{
				"content": "Enter the VPI assigned by your ISP to specify the virtual path between endpoints in an ATM network.",
				"title": "VPI",
				"type": "name"
			},
			{
				"content": "Enter the VCI assigned by your ISP to specify the virtual channel endpoints in an ATM network.",
				"title": "VCI",
				"type": "name"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "Enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID (" + (INCLUDE_WAN_VLAN_ID_MIN) + " - " + (INCLUDE_WAN_VLAN_ID_MAX) + ")",
				"type": "name"
			},
			{
				"content": "Display the Internet Status when you click Save.",
				"title": "Internet Status",
				"type": "name"
			},
			{
				"content": "Select the connection type and enter corresponding parameters provided by your ISP.",
				"title": "Internet Connection Type",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "SFP",
				"type": "title"
			},
			{
				"content": "Small Form-factor Pluggable. If your router has an SFP slot, you can insert a fiber-optic or copper SFP transceiver to provide the router with additional high-speed WAN or LAN interfaces. For specific use cases and transceiver type to be used, please contact us or your ISP.",
				"display": "window['INCLUDE_WISP_DE']",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "Enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID (" + (INCLUDE_WAN_VLAN_ID_MIN) + " - " + (INCLUDE_WAN_VLAN_ID_MAX) + ")",
				"type": "name"
			},
			{
				"content": "Select the connection type and enter corresponding parameters provided by your ISP.",
				"title": "Internet Connection Type",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'EWAN':'EWAN') + "",
				"type": "title"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "Enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID (" + (INCLUDE_WAN_VLAN_ID_MIN) + " - " + (INCLUDE_WAN_VLAN_ID_MAX) + ")",
				"type": "name"
			},
			{
				"content": "Display the Internet Status when you click Save.",
				"title": "Internet Status",
				"type": "name"
			},
			{
				"content": "Select the connection type and enter corresponding parameters provided by your ISP.",
				"title": "Internet Connection Type",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by the ISP. These fields are case-sensitive.",
				"title": "Username/Password",
				"type": "name"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'Internet Connection Setup':'Internet Connection Setup') + ""
	},
	"wanBasicEWAN_MODE": {
		"CONTENT": [
			{
				"content": "You can set up a new Internet connection on this page.",
				"type": "paragraph"
			},
			{
				"content": "It is enabled by default. You can disable it to prohibit Internet access.",
				"display": "INCLUDE_LTEWAN",
				"title": "Mobile Data",
				"type": "name"
			},
			{
				"content": "The device supports three modes of network connection - 4G Preferred, 4G Only, and 3G Only. You can select network mode according to your mobile network standard and the current network condition.",
				"display": "INCLUDE_LTEWAN",
				"title": "Network Mode",
				"type": "name"
			},
			{
				"content": "The name of the profile you've selected.",
				"display": "INCLUDE_LTEWAN",
				"title": "Profile Name",
				"type": "name"
			},
			{
				"content": "Select the type of your PDP (Packet Data Protocol).",
				"display": "INCLUDE_LTEWAN",
				"title": "PDP Type",
				"type": "name"
			},
			{
				"content": "Access Point Name, provided by your ISP. You need to set APN only after selecting the static APN type. You are recommended to keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "APN",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive. You are recommended to keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"content": "Some ISPs need a specific authentication type, please confirm it with your ISP or keep the default value.",
				"display": "INCLUDE_LTEWAN",
				"title": "Authentication Type",
				"type": "name"
			},
			{
				"content": "<br><br>Select the Internet Connection Type and enter the corresponding parameters.",
				"type": "paragraph"
			},
			{
				"content": "Select the checkbox to enable the VLAN ID feature and enter the VLAN ID provided by your ISP.",
				"title": "VLAN ID",
				"type": "name"
			},
			{
				"content": "PPPoE",
				"type": "title"
			},
			{
				"content": "Select the checkbox to enable Internet Domain Feature. You can get the prefix or suffix of your username. And you must enter your username as specified in your service agreement. For example, xxjohn123@internet_service_providername",
				"title": "Enable Internet Domain",
				"type": "name"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive.",
				"title": "PPPoE Username/Password",
				"type": "name"
			},
			{
				"content": "Dynamic IP",
				"type": "title"
			},
			{
				"content": "Select if the IP address and Subnet Mask are assigned automatically by the ISP.",
				"type": "paragraph"
			},
			{
				"content": "Static IP",
				"type": "title"
			},
			{
				"content": "Select if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by the ISP, and enter these information into the corresponding fields.",
				"type": "paragraph"
			},
			{
				"content": "Internet Connection Type L2TP/PPTP",
				"type": "title"
			},
			{
				"content": "Enter the username and password provided by your ISP. These fields are case-sensitive.",
				"title": "Username/Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this if the IP address and Subnet Mask are assigned automatically by your ISP.",
						"title": "Dynamic IP",
						"type": "name"
					},
					{
						"content": "Select this if the IP address, Subnet Mask, Gateway, and DNS addresses are provided by your ISP, and enter these information into the corresponding fields.",
						"title": "Static IP",
						"type": "name"
					}
				],
				"title": "Secondary Connection (Dynamic IP or Static IP)",
				"type": "name"
			},
			{
				"content": "Enter the VPN Server IP Address or Domain Name provided by your ISP.",
				"title": "VPN Server IP/Domain Name",
				"type": "name"
			}
		],
		"TITLE": "Internet Connection Setup"
	},
	"wireguardvpn": {
		"CONTENT": [
			{
				"content": "With Wireguard VPN, you can use the Internet to securely access the network when you are out of home. To use the VPN Service, you need to configure Dynamic DNS Service (recommended) or assign a static IP address for the router's WAN port. And the System Time should be synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"children": [
					{
						"content": [
							"Click Add.",
							{
								"children": [
									{
										"content": "Enter a name for the Wireguard VPN client.",
										"display": "INCLUDE_WISP_DE",
										"title": "Username",
										"type": "name"
									},
									{
										"content": "" + (window['INCLUDE_IPV6']?'Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server. Follow the configuration of the Wiguard server tunnel IP. Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.':'Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server.') + "",
										"display": "INCLUDE_WISP_DE",
										"title": "Tunnel IP",
										"type": "name"
									},
									{
										"content": "" + (window['INCLUDE_IPV6']?'Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0 or ::/, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.According to the Account tunnel IP configuration, if the tunnel IP is for a single-stack IPv4, it is single-stack IPv4; if the tunnel IP is for dual-stack IPv4 and IPv6, it is dual-stack IPv4 and IPv6.':'Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.') + "",
										"display": "INCLUDE_WISP_DE",
										"title": "Allowed IPs/Netmask",
										"type": "name"
									},
									{
										"content": "Select to give a presharedkey of the Wireguard VPN client. It can be used to verify client connection requests with Server Key. It can increase the security of the connection.",
										"display": "INCLUDE_WISP_DE",
										"title": "PresharedKey",
										"type": "name"
									}
								],
								"content": "Configure the parameters according to the following explanation.",
								"display": "INCLUDE_WISP_DE",
								"type": "paragraph"
							},
							"Click Save"
						],
						"display": "INCLUDE_WISP_DE",
						"title": "To add a Wireguard VPN client configuration",
						"type": "step"
					},
					{
						"content": "Then you can click the Download icon to export the configuration file and install on the Wireguard VPN client utility, or click the Share icon to share QR-Code and use mobile Wireguard VPN app to scan it.",
						"display": "INCLUDE_WISP_DE",
						"type": "paragraph"
					}
				],
				"content": "The table displays information of all Wireguard VPN clients on the router.",
				"display": "INCLUDE_WISP_DE",
				"title": "Account List",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_IPV6']?'Enter the Wireguard VPN sever tunnel IP address and netmask.Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.':'Enter the Wireguard VPN sever tunnel IP address and netmask.') + "",
				"title": "Tunnel IP Address/Netmask",
				"type": "name"
			},
			{
				"content": "Enter a communication port number between 1024 and 65535. The default and common service port is 1197.",
				"title": "Listen Port",
				"type": "name"
			},
			{
				"content": "Enter the time interval for sending keepalive messages which Wireguard VPN server use to detect the existence of a connection. The default value is 25 seconds.",
				"title": "Persistent Keepalive",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Client can only access the home network. The client's default route will not be changed.",
						"title": "Home Network Only",
						"type": "name"
					},
					{
						"content": "Client can access the home network, and Internet sites or services with a geographic limitation when you are out of the country. The client's default route will be altered.",
						"title": "Internet and Home Network",
						"type": "name"
					}
				],
				"content": "Select the access type for the Wireguard VPN client.",
				"title": "Client Access",
				"type": "name"
			},
			{
				"content": "Select to give the client a DNS to handle DNS requests from the client ,and then you can access the internet through the VPN",
				"title": "Allow DNS",
				"type": "name"
			},
			{
				"content": "Server Key",
				"type": "title"
			},
			{
				"content": "This is the key used by Wireguard VPN server to verify client connection requests. It will be automatically generated when enable Wireguard VPN server for the first time. Please do not renew it unless necessary. If renewed, then the configuration files corresponding to all Wireguard VPN clients also need to be updated, otherwise the connection cannot be established.",
				"type": "paragraph"
			},
			{
				"content": "Account List",
				"display": "!INCLUDE_WISP_DE",
				"type": "title"
			},
			{
				"content": "The table displays information of all Wireguard VPN clients on the router.",
				"display": "!INCLUDE_WISP_DE",
				"type": "paragraph"
			},
			{
				"content": [
					"Click Add.",
					{
						"children": [
							{
								"content": "Enter a name for the Wireguard VPN client.",
								"display": "!INCLUDE_WISP_DE",
								"title": "Username",
								"type": "name"
							},
							{
								"content": "" + (window['INCLUDE_IPV6']?'Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server. Follow the configuration of the Wiguard server tunnel IP. Supports either single-stack IPv4 or dual-stack IPv4 and IPv6 configurations.':'Enter the tunnel IP of the Wireguard VPN client. It will be automatically generated based on the tunnel IP of the WirGuard VPN server. Please ensure that it is in the same subnet (/24 mask) as the tunnel IP of the Wireguard VPN server.') + "",
								"display": "!INCLUDE_WISP_DE",
								"title": "Tunnel IP",
								"type": "name"
							},
							{
								"content": "" + (window['INCLUDE_IPV6']?'Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0 or ::/, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.According to the Account tunnel IP configuration, if the tunnel IP is for a single-stack IPv4, it is single-stack IPv4; if the tunnel IP is for dual-stack IPv4 and IPv6, it is dual-stack IPv4 and IPv6.':'Enter the IP address of the client traffic that allows to pass through the Wireguard VPN tunnel. The default value is 0.0.0.0/0, which means that all IPv4 traffic from the client will pass through the Wireguard VPN tunnel.') + "",
								"display": "!INCLUDE_WISP_DE",
								"title": "Allowed IPs/Netmask",
								"type": "name"
							}
						],
						"content": "Configure the parameters according to the following explanation.",
						"display": "!INCLUDE_WISP_DE",
						"type": "paragraph"
					},
					"Click Save"
				],
				"display": "!INCLUDE_WISP_DE",
				"title": "To add a Wireguard VPN client configuration",
				"type": "step"
			},
			{
				"content": "Then you can click the Download icon to export the configuration file and install on the Wireguard VPN client utility, or click the Share icon to share QR-Code and use mobile Wireguard VPN app to scan it.",
				"display": "!INCLUDE_WISP_DE",
				"type": "paragraph"
			},
			{
				"content": "VPN Client Installation Guide",
				"type": "title"
			},
			{
				"children": [
					{
						"content": [
							"Select Enable VPN Server.",
							"Configure the Wireguard VPN server parameters (Tunnel IP Address/Netmask, Listen Port, Persistent Keepalive and Client Access) and click Save.",
							"Add a Wireguard VPN client account and click Download icon to export the configuration file.",
							"On the client devices, download and install the Wireguard VPN client utility from the website www.wireguard.com.The official supported platforms include Windows, Mac OSX, and Linux.",
							"Launch the Wireguard VPN client utility and add a new VPN connection using the saved configuration file to connect the client device to the VPN server."
						],
						"title": "To connect the client devices to the Wireguard VPN server",
						"type": "step"
					}
				],
				"content": "Before you configure the Wireguard VPN server, please configure Dynamic DNS Service (recommended) or assign a static IP address for WAN port. And make sure the external port of NAT settings is not the service port, and the System Time is synchronized with Internet.",
				"type": "paragraph"
			},
			{
				"content": "Note To learn more about Wireguard VPN clients, visit the website www.wireguard.com.",
				"type": "paragraph"
			}
		],
		"TITLE": "Wireguard VPN"
	},
	"wirelessAdv": {
		"CONTENT": [
			{
				"content": "" + (window['INCLUDE_WISP_DE']?`This section allows you to configure the parameters of traffic transmission rules in WiFi networks. It's recommended to keep the default settings if you are not sure of the proper ones.`:`This section allows you to configure the parameters of traffic transmission rules in wireless networks. It's recommended to keep the default settings if you are not sure of the proper ones.`) + "",
				"display": "INCLUDE_WIFI_6G != 1",
				"title": "2.4GHz | 5GHz Advanced Settings",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?`This section allows you to configure the parameters of traffic transmission rules in WiFi networks. It's recommended to keep the default settings if you are not sure of the proper ones.`:`This section allows you to configure the parameters of traffic transmission rules in wireless networks. It's recommended to keep the default settings if you are not sure of the proper ones.`) + "",
				"display": "INCLUDE_WIFI_6G == 1",
				"title": "2.4GHz | 5GHz | 6GHz Advanced Settings",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Enter a value between 40 and 1000 in milliseconds to determine the duration between beacon packets that are broadcasted by the router to synchronize the WiFi network. The default is 100 milliseconds.':'Enter a value between 40 and 1000 in milliseconds to determine the duration between beacon packets that are broadcasted by the router to synchronize the wireless network. The default is 100 milliseconds.') + "",
				"title": "Beacon Interval",
				"type": "name"
			},
			{
				"content": "Enter a value between 1 and 2346 to determine the packet size of data transmission through the router. By default, the RTS (Request to Send) Threshold size is 2346. If the packet size is greater than the preset threshold, the router sends Request to Send frames to a particular receiving station and negotiates the sending of a data frame, or else the packet will be sent immediately.",
				"title": "RTS Threshold",
				"type": "name"
			},
			{
				"content": "This value determines the internal of DTIM (Delivery Traffic Indication Message). Enter a value between 1 and 255 internals. The default interval is 1, indicating the DTIM interval is the same as Beacon Interval.",
				"title": "DTIM Interval",
				"type": "name"
			},
			{
				"content": "Enter the number of seconds (minimum 30) to control the time interval for the encryption key automatic renewal. The default is 0, indicating no key renewal.",
				"title": "Group Key Update Period",
				"type": "name"
			},
			{
				"content": "This feature guarantees the packets with high-priority messages being transmitted preferentially. WMM is enabled compulsively under 802.11n or 802.11ac mode. It is strongly recommended to enable WMM.",
				"title": "" + (window['INCLUDE_WISP_DE']?'WMM (WiFi Multimedia)':'WMM') + "",
				"type": "name"
			},
			{
				"content": "This function is enabled by default and recommended to increase the packet capacity by the GI (Guard Interval) time.",
				"title": "Short GI",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'If you want to confine and restrict all WiFi devices connected to the network from interacting with each other, but still able to access the Internet, select the checkbox to enable AP Isolation.':'If you want to confine and restrict all wireless devices connected to the network from interacting with each other, but still able to access the Internet, select the checkbox to enable AP Isolation.') + "",
				"title": "AP Isolation",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the Airtime Fairness(ATF) feature that allows you to optimize the throughput of each flow. The ATF traffic scheduler uses the per-destination airtime targets to balance airtime usage across flow destinations.",
				"display": "INCLUDE_WIFI_ATF",
				"title": "Airtime Fairness",
				"type": "name"
			},
			{
				"content": "This feature allows a client device to roam quickly in environments implementing the WPA2 Enterprise security, by ensuring that the client device does not need to re-authenticate to the RADIUS server every time it roams from one access point to another. It’s recommended that you keep the feature enabled for better roaming experiences.",
				"display": "INCLUDE_WIFI_11R",
				"title": "Fast Roaming (802.11r)",
				"type": "name"
			},
			{
				"content": "Zero-Wait DFS (Dynamic Frequency Selection) allows the router to immediately reselect a new channel once radar signal is detected on a channel allocated to radar devices to ensure lag-free network experience.",
				"display": "INCLUDE_WIFI_ZERO_WAIT_DFS",
				"title": "Zero-Wait DFS",
				"type": "name"
			},
			{
				"content": "WDS",
				"display": "0",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'WDS (Wireless Distribution System) Bridging feature allows you to extend the WiFi network coverage by bridging with an AP (access point) in a wireless LAN (local area network).':'WDS(Wireless Distribution System) Bridging feature allows you to extend the wireless network coverage by bridging with an AP (access point) in a wireless LAN (local area network).') + "",
				"display": "0",
				"title": "2.4GHz/5GHz WDS",
				"type": "name"
			},
			{
				"content": [
					"" + (window['INCLUDE_WISP_DE']?'Select to enable the WDS Bridging.':'Select Enable the WDS Bridging.') + "",
					"To bridge a network by Scan feature: click Scan to scan and display all available networks and select the network you want to bridge with. The SSID (network name), MAC Address, and Security will be automatically populated.<br/>Or to bridge a network manually: enter the SSID (network name) and MAC Address of the network to be bridged. Select a Security type and enter related parameters, which should be the same as the network to be bridged.",
					"Click <b>Save</b>."
				],
				"display": "0",
				"title": "To enable WDS",
				"type": "step"
			}
		],
		"TITLE": "Advanced Settings"
	},
	"wirelessBasic": {
		"CONTENT": [
			{
				"content": "You can configure the " + (window['INCLUDE_WISP_DE']?'Wi-Fi':'wireless') + " settings (SSID, password, etc.) on this page.",
				"type": "paragraph"
			},
			{
				"content": "Select this checkbox to enable Band Steering. This function helps devices run faster by assigning them to best wireless bands based on actual conditions to balance network demands.",
				"display": "INCLUDE_WIFI_BANDSTEERING && INCLUDE_ONEMESH",
				"title": "" + (window['INCLUDE_WISP_DE']?'Band Steering':'BandSteering') + "",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.",
				"display": "INCLUDE_WIFI_BANDSTEERING && INCLUDE_EASYMESH",
				"title": "" + (window['INCLUDE_WISP_DE']?'Band Steering':'BandSteering') + "",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select this checkbox to enable the 2.4GHz/5GHz/6GHz WiFi radio frequency.':'Select this checkbox to enable the 2.4GHz/5GHz wireless radio frequency.') + "",
				"display": "INCLUDE_WIFI_6G != 1",
				"title": "" + (window['INCLUDE_WISP_DE']?'2.4GHz/5GHz Wi-Fi':'2.4GHz/5GHz Wireless Network') + "",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the 2.4GHz/5GHz/6GHz wireless radio frequency.",
				"display": "INCLUDE_WIFI_6G == 1",
				"title": "2.4GHz/5GHz/6GHz Wireless Network",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the MLO network.",
				"display": "INCLUDE_WIFI_MLO == 1",
				"title": "MLO Network",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'We recommend that you modify the Wi-Fi name (SSID) to your own one. Please note that this field is case-sensitive, so the letter casing matters.':'You are recommended to change the network name (SSID). This field is case-sensitive.') + "",
				"title": "" + (window['INCLUDE_WISP_DE']?'Wi-Fi Name (SSID)':'Network Name (SSID)') + "",
				"type": "name"
			},
			{
				"content": "Select if you want to hide the 2.4GHz/5GHz network name (SSID) from the wireless network list. Once selected, the SSID will not be broadcast and you need to manually join the network.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Change your Wi-Fi password to one of your choice. Your new password can be between 8 and 63 characters in length and can include ASCII characters (both uppercase and lowercase) as well as hexadecimal characters.':'Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters. This field is case-sensitive.') + "",
				"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
				"title": "Password",
				"type": "name"
			},
			{
				"children": [
					{
						"content": [
							"The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
							"The password should not have consecutive identical characters and should not be the same as Network Name (SSID)."
						],
						"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
						"title": "Enter a password that meets the following requirements:",
						"type": "step"
					}
				],
				"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
				"title": "Password",
				"type": "name"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'Wi-Fi Settings':'Wireless Settings') + ""
	},
	"wirelessExtended": {
		"CONTENT": [
			{
				"content": "Enable or disable the  wireless function of the Ranger Extender.",
				"title": "Extended funtion",
				"type": "name"
			},
			{
				"content": "Select 2.4GHz or 5GHz to change the corresponding settings.",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "You are recommended to change the network name (SSID). This field is case-sensitive.",
				"title": "Network Name (SSID)",
				"type": "name"
			},
			{
				"content": "Select if you want to hide the network name (SSID) from the wireless network list. When selected, the SSID will not be broadcast and you need to manually join the network.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "Select this option to disable the wireless security. This is not recommended.",
						"title": "No Security",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select a security version. WPA2-PSK is more secure. If you are not sure, select Auto.",
								"title": "Version",
								"type": "name"
							},
							{
								"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
								"title": "Encryption",
								"type": "name"
							},
							{
								"content": "Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.",
								"title": "Password",
								"type": "name"
							}
						],
						"content": "Select this option to enable the wireless security. This is highly recommended to protect the wireless network from unauthorized access. If selected, configure the following.",
						"title": "WPA/WPA2 Personal",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select an authentication type for the wireless network. If you are not sure, select Auto.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"title": "Type",
								"type": "name"
							},
							{
								"content": "Select which of the four keys will be used and create a WEP key in the Key Value field. Wireless clients need to enter the matching WEP key to connect to your network.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"title": "Key Selected",
								"type": "name"
							},
							{
								"content": "Either use ASCII format or select Hexadecimal. ASCII format is a combination of alphabetic and numeric characters. Hexadecimal format is a combination of the number (0-9) and letters (A-F, a-f).",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"title": "WEP Key Format",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "Allows you to enter 10 hexadecimal digits (0-9, A-F, a-f) or 5 ASCII characters into the WEP Value field.",
										"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
										"title": "64-bit",
										"type": "name"
									},
									{
										"content": "Allows you to enter 26 hexadecimal digits (0-9, A-F, a-f) or 13 ASCII characters into the WEP Value field.",
										"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
										"title": "128-bit",
										"type": "name"
									}
								],
								"content": "Select a WEP key length.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"title": "Key Type",
								"type": "name"
							},
							{
								"content": "Create a WEP key.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"title": "Key Value",
								"type": "name"
							}
						],
						"content": "Select this option to enable basic authentication method if any of the client devices can only access the wireless using WEP (Wired Equivalent Privacy).",
						"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
						"title": "WEP",
						"type": "name"
					}
				],
				"content": "Select one of the following security options",
				"title": "Security",
				"type": "name"
			},
			{
				"content": "Select either High, Middle, or Low to specify the data transmit power. The default and recommended setting is High.",
				"title": "Transmit Power",
				"type": "name"
			}
		],
		"TITLE": "Extended Network Settings"
	},
	"wirelessHost": {
		"CONTENT": [
			{
				"content": "If network roaming is enabled, STA will roam between the Range Extender and RooAP automatically according to the  wireless environment.",
				"display": "0",
				"title": "Netwwork Roaming",
				"type": "name"
			},
			{
				"content": "Enable or disable to connect the extender to an existing 2.4GHz/5GHz network.",
				"title": "Connect to 2.4GHz/5GHz Network",
				"type": "name"
			},
			{
				"content": "Enter the case-sensitive SSID of the host network which the extender will be connecting to, or click <b>Wireless Scanner</b> and select a Wi-Fi network.",
				"title": "Host  SSID",
				"type": "name"
			},
			{
				"content": "Click this button to scan and display all available Wi-Fi networks within range that you want the extender to connect to. Once a network is selected, the SSID of that network will automatically populate.",
				"title": "Scan",
				"type": "name"
			},
			{
				"content": "Select one of the security options to match with the host network.",
				"title": "Security",
				"type": "name"
			},
			{
				"content": "This option disables the wireless security.",
				"title": "No Security",
				"type": "name"
			},
			{
				"content": "This option supports only TKIP (Temporal Key Integrity Protocol) which provides a good level of security.",
				"title": "WPA-PSK",
				"type": "name"
			},
			{
				"content": "This option supports AES (Advanced  encryption ) encryption that provides a better level of security than WPA-PSK. It is recommended.",
				"title": "WPA2-PSK",
				"type": "name"
			},
			{
				"content": "This option is the most basic form of wireless security that can be used if your client devices can only access wireless using WEP (Wired Equivalent Privacy).",
				"title": "WEP",
				"type": "name"
			}
		],
		"TITLE": "Connect to Host Network"
	},
	"wirelessLanStat": {
		"CONTENT": [
			{
				"content": "This table displays Traffic statistics of all online clients.",
				"type": "paragraph"
			}
		],
		"TITLE": "LAN Clients Traffic statistics"
	},
	"wirelessSchedule": {
		"CONTENT": [
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'With WiFi Schedule, you can turn off WiFi during a specific period. For example, between 00:00 am and 07:00 am.':'With Wireless Schedule, you can disable the wireless signal during a specific period. For example, you can turn off the wireless signal between 00:00 am and 07:00 am.') + "",
				"type": "paragraph"
			},
			{
				"content": "<strong>Note</strong><br> This function will enable the WiFi radio first.",
				"type": "paragraph"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'WiFi Schedule':'Wireless Schedule') + ""
	},
	"wirelessSettings": {
		"CONTENT": [
			{
				"content": "Select 2.4GHz or 5GHz to change the corresponding settings.",
				"display": "INCLUDE_WIFI_6G != 1",
				"section": "s_wireless_settings",
				"title": "2.4GHz | 5GHz",
				"type": "name"
			},
			{
				"content": "Select 2.4GHz, 5GHz or 6GHz to change the corresponding settings.",
				"display": "INCLUDE_WIFI_6G == 1",
				"section": "s_wireless_settings",
				"title": "2.4GHz | 5GHz | 6GHz",
				"type": "name"
			},
			{
				"content": "With MLO, WiFi 7 supports establishing multiple links between the Station (STA, such as your phone) and WiFi access point (AP, such as your router). For clients supporting MLO, enable MLO can increase throughput, reduce latency, and improve reliability.",
				"display": "INCLUDE_WIFI_MLO == 1",
				"section": "s_mlo_settings",
				"title": "MLO",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.",
				"display": "INCLUDE_WIFI_BANDSTEERING == 1 && !INCLUDE_WISP_DE",
				"section": "s_band_steering",
				"title": "BandSteering",
				"type": "name"
			},
			{
				"content": "OFDMA enables multiple users to transmit data simultaneously, and thus greatly improves speed and efficiency. Noted that only when your clients also support OFDMA, can you fully enjoy the benefits.",
				"display": "INCLUDE_WIFI_OFDMA == 1",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'OFDMA (Orthogonal Frequency-Division Multiple Access)':'OFDMA') + "",
				"type": "name"
			},
			{
				"content": "Target Wake Time allows 802.11ax routers and clients to negotiate their periods to transmit and receive data packets. Clients only wake up at TWT sessions and remain in sleep mode for the rest of the time, which significantly extend their battery life.",
				"display": "INCLUDE_WIFI_TWT == 1",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'TWT (Target Wake Time)':'TWT') + "",
				"type": "name"
			},
			{
				"content": "BSS Coloring is a way to address the increased spatial reuse rate due to overlapping basic service sets (OBSS) and to reduce the competitive overhead of the MAC tier due to overlapping BSS.",
				"display": "INCLUDE_WIFI_BSSCOLOR == 1",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'BSS Coloring':'BSS Color') + "",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Tick this checkbox to turn on the WiFi network.':'Tick this checkbox to turn on the wireless network.') + "",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Radio':'Wireless Radio') + "",
				"type": "name"
			},
			{
				"content": "You are recommended to change the network name (SSID). This field is case-sensitive.",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'Wi-Fi Name (SSID)':'Network Name (SSID)') + "",
				"type": "name"
			},
			{
				"content": "Select if you want to hide the network name (SSID) from the wireless network list. When selected, the SSID will not be broadcast and you need to manually join the network.",
				"section": "s_wireless_settings",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "" + (window['INCLUDE_WISP_DE']?'Select this option to disable the WiFi Encryption. It will put your home network at high risk and is not recommended.':'Select this option to disable the wireless security. This is not recommended.') + "",
						"section": "s_wireless_settings",
						"title": "" + (window['INCLUDE_WISP_DE']?'No Encryption':'No Security') + "",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select a security version. WPA3-SAE is more secure, but make sure your wireless clients support this. If you are not sure, select Auto.'",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "Version",
								"type": "name"
							},
							{
								"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "Encryption",
								"type": "name"
							},
							{
								"content": "Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.",
								"display": "!INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
								"section": "s_wireless_settings",
								"title": "Password",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
										"display": "!INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
										"section": "s_wireless_settings",
										"title": "1",
										"type": "name"
									},
									{
										"content": "The password should not have consecutive identical characters and should not be the same as Network Name (SSID).",
										"display": "!INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
										"section": "s_wireless_settings",
										"title": "2",
										"type": "name"
									}
								],
								"content": "Enter a password that meets the following requirements:",
								"display": "!INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"section": "s_wireless_settings",
								"title": "Password",
								"type": "name"
							}
						],
						"content": "" + (window['INCLUDE_WISP_DE']?'Select this option to enable the wireless encryption. It is highly recommended to protect the wireless network from unauthorized access. If selected, configure the following for the security options:':'Select this option to enable the wireless security. This is highly recommended to protect the wireless network from unauthorized access. If selected, configure the following.') + "",
						"section": "s_wireless_settings",
						"title": "WPA/WPA2/WPA3 Personal",
						"type": "name"
					},
					{
						"content": "Select a security version. WPA3-SAE is more secure. However, please make sure your WiFi device support WPA3-SAE before enabling it. If you are not sure, please select Auto.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "Version",
						"type": "name"
					},
					{
						"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "Encryption",
						"type": "name"
					},
					{
						"content": "Enter a wireless password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters into this field.",
						"display": "INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
						"section": "s_wireless_settings",
						"title": "Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
								"display": "INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"section": "s_wireless_settings",
								"title": "1",
								"type": "name"
							},
							{
								"content": "The password should not have consecutive identical characters and should not be the same as Network Name (SSID).",
								"display": "INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"section": "s_wireless_settings",
								"title": "2",
								"type": "name"
							}
						],
						"content": "Enter a password that meets the following requirements:",
						"display": "INCLUDE_WISP_DE && INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
						"section": "s_wireless_settings",
						"title": "Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select a security version. WPA2 is more secure. If you are not sure, select Auto.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "Version",
								"type": "name"
							},
							{
								"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "Encryption",
								"type": "name"
							},
							{
								"content": "Enter the IP address of the RADIUS server.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "RADIUS Server IP",
								"type": "name"
							},
							{
								"content": "Enter the port number of the RADIUS server.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "RADIUS Server Port",
								"type": "name"
							},
							{
								"content": "Enter the shared password of the RADIUS server.",
								"display": "!INCLUDE_WISP_DE",
								"section": "s_wireless_settings",
								"title": "RADIUS Server Password",
								"type": "name"
							}
						],
						"content": "Select this option to enable the more advanced authentication method using a RADIUS (Remote Authentication Dial In User Service) server. If selected, WPS function will be disabled.",
						"section": "s_wireless_settings",
						"title": "WPA/WPA2 Enterprise",
						"type": "name"
					},
					{
						"content": "Select a security version. WPA2 is more secure. If you are not sure, select Auto.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "Version",
						"type": "name"
					},
					{
						"content": "Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "Encryption",
						"type": "name"
					},
					{
						"content": "Enter the IP address of the RADIUS server.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "RADIUS Server IP",
						"type": "name"
					},
					{
						"content": "Enter the port number of the RADIUS server.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "RADIUS Server Port",
						"type": "name"
					},
					{
						"content": "Enter the shared password of the RADIUS server.",
						"display": "INCLUDE_WISP_DE",
						"section": "s_wireless_settings",
						"title": "RADIUS Server Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "Select an authentication type for the wireless network. If you are not sure, select Auto.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"section": "s_wireless_settings",
								"title": "Type",
								"type": "name"
							},
							{
								"content": "Select which of the four keys will be used and create a WEP key in the Key Value field. Wireless clients need to enter the matching WEP key to connect to your network.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"section": "s_wireless_settings",
								"title": "Key Selected",
								"type": "name"
							},
							{
								"content": "Either use ASCII format or select Hexadecimal. ASCII format is a combination of alphabetic and numeric characters. Hexadecimal format is a combination of the number (0-9) and letters (A-F, a-f).",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"section": "s_wireless_settings",
								"title": "WEP Key Format",
								"type": "name"
							},
							{
								"children": [
									{
										"content": "Allows you to enter 10 hexadecimal digits (0-9, A-F, a-f) or 5 ASCII characters into the WEP Value field.",
										"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
										"section": "s_wireless_settings",
										"title": "64-bit",
										"type": "name"
									},
									{
										"content": "Allows you to enter 26 hexadecimal digits (0-9, A-F, a-f) or 13 ASCII characters into the WEP Value field.",
										"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
										"section": "s_wireless_settings",
										"title": "128-bit",
										"type": "name"
									}
								],
								"content": "Select a WEP key length.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"section": "s_wireless_settings",
								"title": "Key Type",
								"type": "name"
							},
							{
								"content": "Create a WEP key.",
								"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
								"section": "s_wireless_settings",
								"title": "Key Value",
								"type": "name"
							}
						],
						"content": "Select this option to enable basic authentication method if any of the client devices can only access the wireless using WEP (Wired Equivalent Privacy).",
						"display": "INCLUDE_WIFI_NO_WEP_ENCRYPTION == 0",
						"section": "s_wireless_settings",
						"title": "WEP",
						"type": "name"
					}
				],
				"content": "" + (window['INCLUDE_WISP_DE']?'Select one of the following security options':'Select one of the following security options') + "",
				"section": "s_wireless_settings",
				"title": "" + (window['INCLUDE_WISP_DE']?'Encryption':'Security') + "",
				"type": "name"
			},
			{
				"content": "Select a transmission mode.",
				"section": "s_wireless_settings",
				"title": "Mode",
				"type": "name"
			},
			{
				"content": "When PSC (Preferred Scanning Channel) is enabled, only channels with higher connectivity will be reserved to ensure 6GHz device connections.",
				"display": "INCLUDE_WIFI_6G == 1",
				"section": "s_wireless_settings",
				"title": "PSC",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select an operating channel for the WiFi network. It is recommended to leave the channel to Auto if you are not experiencing the intermittent WiFi connection issue.':'Select an operating channel for the wireless network. It is recommended to leave the channel to Auto if you are not experiencing the intermittent wireless connection issue.') + "",
				"section": "s_wireless_settings",
				"title": "Channel",
				"type": "name"
			},
			{
				"content": "Select a channel width (bandwidth) for the wireless network. If you are not sure, select Auto.",
				"section": "s_wireless_settings",
				"title": "Channel Width",
				"type": "name"
			},
			{
				"content": "Select either High, Middle, or Low to specify the data transmit power. The default and recommended setting is High.",
				"section": "s_wireless_settings",
				"title": "Transmit Power",
				"type": "name"
			},
			{
				"content": "Tick this checkbox to enable the WiFi hardware button.",
				"display": "INCLUDE_TP_GPIO_BTN_FUNC_CTRL && (INCLUDE_TP_GPIO_BTN_WIFI || INCLUDE_TP_GPIO_BTN_WIFI_WPS)",
				"section": "s_wireless_settings",
				"title": "WiFi Button",
				"type": "name"
			},
			{
				"content": "Perform wireless channel optimization to improve the quality of your wireless signal. You can choose automatic optimization (set execution policies for periodic automatic execution) or immediate optimization (perform only once)",
				"section": "s_wireless_settings",
				"title": "Channel Optimization",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable Band Steering. This function allows each of the router's wireless bands to use the same wireless settings. The router can balance network demand and assign devices to the optimum band.",
				"display": "INCLUDE_WIFI_BANDSTEERING == 1 && INCLUDE_WISP_DE",
				"section": "s_band_steering",
				"title": "Band Steering",
				"type": "name"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'WiFi Settings':'Wireless Settings') + ""
	},
	"wirelessStat": {
		"CONTENT": [
			{
				"content": "This table displays details of all connected wireless clients.",
				"type": "paragraph"
			}
		],
		"TITLE": "" + (window['INCLUDE_WISP_DE']?'Online WiFi Clients':'Online Wireless Clients') + ""
	},
	"wlGuestDulBandAdv": {
		"CONTENT": [
			{
				"content": "Guest Network allows you to set up a separate wireless network with a separate network name (SSID) and password that your guests can use to access the Internet.",
				"type": "paragraph"
			},
			{
				"content": "Settings",
				"type": "title"
			},
			{
				"content": "This function allows you to provide Wi-Fi access for guests without disclosing the main network.",
				"type": "paragraph"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select this checkbox to allow the WiFi devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.':'Select this checkbox to allow the wireless devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.') + "",
				"title": "Allow Guests to Access Each Other",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?`Select this checkbox to allow the WiFi devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as Neighbor Discovery Protocol, Samba, Ping, and FTP.`:`Select this checkbox to allow the wireless devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as network neighbors, Samba, Ping, and FTP.`) + "",
				"display": "INCLUDE_EASYMESH_TS == 0",
				"title": "Allow Guests to Access My Local Network",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select this checkbox to allow WiFi devices on the Guest Network to access the contents on your shared USB storage.':'Select this checkbox to allow wireless devices on the Guest Network to access the contents on your shared USB storage.') + "",
				"display": "0",
				"title": "Allow Guests to Access My USB Storage Sharing",
				"type": "name"
			},
			{
				"content": "Select this checkbox to configure QoS (Quality of Service) priority for the Guest Network.",
				"display": "0",
				"title": "QoS Settings",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'2.4GHz/5GHz WiFi':'2.4GHz/5GHz Wireless') + "",
				"display": "INCLUDE_WIFI_6G != 1",
				"type": "title"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'2.4GHz/5GHz/6GHz WiFi':'2.4GHz/5GHz/6GHz Wireless') + "",
				"display": "INCLUDE_WIFI_6G == 1",
				"type": "title"
			},
			{
				"content": "Select this checkbox to enable the Guest Network feature.",
				"title": "" + (window['INCLUDE_WISP_DE']?'Enable Guest WiFi':'Enable Guest Network') + "",
				"type": "name"
			},
			{
				"content": "Either use the default Guest SSID or create a new name (up to 32 characters).",
				"title": "Network Name (SSID)",
				"type": "name"
			},
			{
				"content": "Select this checkbox if you want to hide the Guest SSID from the Wi-Fi network list.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "" + (window['INCLUDE_WISP_DE']?'Select this option to disable the WiFi encryption. It will lead to network security risks and is not recommended.':'Select this option to disable the wireless security. This is not recommended.') + "",
						"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Security off':'No Security') + "",
						"type": "name"
					},
					{
						"content": "" + (window['INCLUDE_WISP_DE']?'Select this option to enable WiFi encryption. This is highly recommended to protect the Guest Network from unauthorized access. Please select also the encryption method as following:':'Select this option to enable the wireless security. This is highly recommended to protect the Guest Network from unauthorized access. If selected, configure the following.') + "",
						"title": "WPA/WPA2-Personal",
						"type": "name"
					},
					{
						"content": "Select a security version. WPA2-PSK is more secure. If you are not sure, select Auto.",
						"title": "Version",
						"type": "name"
					},
					{
						"content": "" + (window['INCLUDE_WISP_DE']?'Select a security encryption type. AES is suggested. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n (WiFi 5) mode. Besides, using TKIP will disable the WPS function. If you are not sure, please select Auto.':'Select a security encryption type. AES is more secure. It is NOT recommended to use the TKIP encryption if the router operates in 802.11n mode. Besides, using TKIP will disable the WPS function. If you are not sure, select Auto.') + "",
						"title": "Encryption",
						"type": "name"
					},
					{
						"content": "Create a password between 8 and 63 ASCII characters, or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).",
						"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
						"title": "Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"title": "1",
								"type": "name"
							},
							{
								"content": "" + (window['INCLUDE_WISP_DE']?'The password should not have consecutive identical characters and should not be the same as WiFi name (SSID).':'The password should not have consecutive identical characters and should not be the same as Network Name (SSID).') + "",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"title": "2",
								"type": "name"
							}
						],
						"content": "Enter a password that meets the following requirements:",
						"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
						"title": "Password",
						"type": "name"
					}
				],
				"content": "Select one of the following security options",
				"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Security':'Security') + "",
				"type": "name"
			}
		],
		"TITLE": "Guest Network"
	},
	"wlGuestDulBandBasic": {
		"CONTENT": [
			{
				"content": "This function allows you to provide Wi-Fi access for guests without disclosing the main network.",
				"type": "paragraph"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?'Select this checkbox to allow the WiFi end-devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.':'Select this checkbox to allow the wireless devices on the Guest Network to communicate with each other via methods such as network neighbors, Samba, Ping, and FTP.') + "",
				"title": "Allow Guests to Access Each Other",
				"type": "name"
			},
			{
				"content": "" + (window['INCLUDE_WISP_DE']?`Select this checkbox to allow the WiFi devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as network neighbors, Samba, Ping, and FTP.`:`Select this checkbox to allow the wireless devices on the Guest Network to communicate with the devices connected to the router's LAN ports or main network via methods such as network neighbors, Samba, Ping, and FTP.`) + "",
				"display": "INCLUDE_EASYMESH_TS == 0",
				"title": "Allow Guests to Access My Local Network",
				"type": "name"
			},
			{
				"content": "Select this checkbox to allow wireless devices on the Guest Network to access the shared contents on your USB storage device.",
				"display": "INCLUDE_USB_STORAGE == 1",
				"title": "Allow Guests to Access My USB Storage Sharing",
				"type": "name"
			},
			{
				"content": "Select this checkbox to enable the Guest Network feature.",
				"title": "Enable Guest Network",
				"type": "name"
			},
			{
				"content": "Either use the default Guest SSID or create a new name (up to 32 characters).",
				"title": "" + (window['INCLUDE_WISP_DE']?'WiFi Name (SSID)':'Network Name (SSID)') + "",
				"type": "name"
			},
			{
				"content": "Select this checkbox if you want to hide the Guest SSID from the Wi-Fi network list.",
				"title": "Hide SSID",
				"type": "name"
			},
			{
				"children": [
					{
						"content": "By default, the Guest Network security is set to No Security; anyone can access.",
						"title": "No Security",
						"type": "name"
					},
					{
						"content": "Create a password for the Guest Network between 8 and 63 ASCII characters or between 8 and 64 hexadecimal characters (0-9, a-f, A-F).",
						"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK != 1",
						"title": "Set Password",
						"type": "name"
					},
					{
						"children": [
							{
								"content": "The password should contain 10 to 63 ASCII characters or 64 hexadecimal characters. The ASCII characters should contain at least 1 uppercase letter, 1 lowercase letter and 1 digit.",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"title": "1",
								"type": "name"
							},
							{
								"content": "" + (window['INCLUDE_WISP_DE']?'The password should not have consecutive identical characters and should not be the same as WiFi Name (SSID).':'The password should not have consecutive identical characters and should not be the same as Network Name (SSID).') + "",
								"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
								"title": "2",
								"type": "name"
							}
						],
						"content": "Enter a password that meets the following requirements:",
						"display": "INCLUDE_CLS_L4_WIFI_PWD_CHECK == 1",
						"title": "Set Password",
						"type": "name"
					}
				],
				"content": "Select a security option for the Guest Network",
				"title": "Security",
				"type": "name"
			}
		],
		"TITLE": "Guest Network"
	},
	"wps": {
		"CONTENT": [
			{
				"content": "WPS (Wi-Fi Protected Setup) provides you with an easier approach to set up a security-protected Wi-Fi connection.",
				"section": "s_wps_settings",
				"type": "paragraph"
			},
			{
				"content": "This method allows you to easily connect any WPS-enabled device to the wireless network. Click the Start WPS button on the screen. Within two minutes, press the WPS button on the client device.",
				"section": "s_wps_settings",
				"title": "Push Button (recommended)",
				"type": "name"
			},
			{
				"content": "The default PIN can be found on the label of the router. Click Generate to get a new PIN or click Default to restore the current PIN to its factory default PIN.",
				"display": "!window['INCLUDE_ITTIM']",
				"section": "s_router_pin",
				"title": "Router's PIN",
				"type": "name"
			},
			{
				"content": "This method allows you to add a wireless device manually. Enter the device's PIN in the field and then click Connect.",
				"section": "s_wps_settings",
				"title": "Client's PIN",
				"type": "name"
			}
		],
		"TITLE": "WPS"
	},
	"wtfast": {
		"CONTENT": [
			{
				"content": "Game Server Acceleration automatically optimizes route selection, connecting your gaming device with WTFast Application to the game server via the shortest route for the lowest latency and ping time.",
				"type": "paragraph"
			}
		],
		"TITLE": "Game Server Acceleration"
	}
};
})(jQuery);